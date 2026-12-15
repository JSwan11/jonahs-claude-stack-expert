"""Switch the guards on and off. Nothing here runs by itself, and nothing is on until you name it.

  python guards.py list                      what each guard does
  python guards.py on danger-guard           switch on the ones you name
  python guards.py off danger-guard          switch some off   (off all: every one, and its files)
  python guards.py status                    what's on, and any problems
  python guards.py prove                     run each guard that's on against a good and a bad example

Add  --project FOLDER  to use that project's private settings file, .claude/settings.local.json, in place of yours.

`on` copies the scripts to a folder of their own inside your Claude Code folder, so a plugin update can't pull them out
from under your settings. It backs your settings file up first, adds its own entries and leaves every other one alone.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from guard_common import config_dir, home_dir  # noqa: E402

SHARED = ("guard_common.py", "command_reader.py")

# name: what it does, what it costs you, then its hooks as (event, matcher, seconds allowed, runs alongside)
GUARDS = {
    "secret-guard": {
        "does": "Stops a git commit when a line it adds looks like a live key or password. Never shows the value.",
        "cost": "About a second on each commit. Now and then it stops something harmless, and tells you how to allow it.",
        "hooks": [("PreToolUse", "Bash|PowerShell", 30, False)]},
    "danger-guard": {
        "does": "Stops commands that destroy work: force pushes, hard resets, deleting a whole folder such as your project "
                "or home, closing programs by name, git stash. Says what to do instead.",
        "cost": "A fraction of a second on each command. You can still run the command yourself by typing ! in front.",
        "hooks": [("PreToolUse", "Bash|PowerShell", 10, False)]},
    "read-once": {
        "does": "Stops Claude rereading lines that are already in the chat when the file hasn't changed.",
        "cost": "A fraction of a second on each read. If Claude asks for the same lines again, the second ask goes through.",
        "hooks": [("PreToolUse", "Read", 10, False), ("PostToolUse", "Read", 10, False),
                  ("SessionStart", "compact|clear", 10, False)]},
    "proof-guard": {
        "does": "When a reply says something was saved, committed, pushed or tested and the chat shows no command that did "
                "it, sends the reply back once.",
        "cost": "One extra turn when it fires. It reads plain English, so it misses some claims and questions a few good ones.",
        "hooks": [("Stop", "", 30, False)]},
    "loop-breaker": {
        "does": "After the same call fails three times, tells Claude so, so it tries something else. Never blocks.",
        "cost": "A fraction of a second when a call fails.",
        "hooks": [("PostToolUseFailure", "", 10, False), ("PostToolUse", "Bash|PowerShell", 10, True)]},
}

# Python exits with code 2 when its script is missing, and to Claude Code a 2 means "block this". So each hook starts its
# guard through these few lines, which turn any failure into code 1: a notice on screen, and the work goes ahead.
LAUNCH = """import runpy,sys
sys.argv=sys.argv[1:]
why=0
try: runpy.run_path(sys.argv[0],run_name='__main__')
except SystemExit as e: why=e.code
except BaseException as e: why=type(e).__name__
if why: sys.exit('Skipped a guard that could not run: %s (%s)'%(sys.argv[0],why))
"""


class Stop(Exception):
    """Something isn't right. The message says what, and nothing has been changed."""


def bin_dir():
    return home_dir() / "bin"


def script_name(guard):
    return guard.replace("-", "_") + ".py"


# ------------------------------------------------------------------------------- the settings file

def settings_path(project):
    if not project:
        return config_dir() / "settings.json"
    folder = Path(project).expanduser()
    if not folder.is_dir():
        raise Stop(f"There's no folder at {folder}.")
    return folder.resolve() / ".claude" / "settings.local.json"


def no_repeats(pairs):
    seen = dict(pairs)
    if len(seen) != len(pairs):
        raise ValueError("the same name appears twice in one block")
    return seen


def load(path):
    """(raw bytes or None, settings). Refuses anything it couldn't put back exactly as it was."""
    if not path.exists():
        return None, {}
    raw = path.read_bytes()
    try:
        data = json.loads(raw.decode("utf-8-sig") or "{}", object_pairs_hook=no_repeats)
    except ValueError as exc:
        raise Stop(f"{path} isn't valid JSON ({exc}), so it needs fixing first.")
    hooks = data.get("hooks", {}) if isinstance(data, dict) else None
    if not isinstance(hooks, dict) or not all(
            isinstance(groups, list) and all(isinstance(g, dict) and isinstance(g.get("hooks", []), list) for g in groups)
            for groups in hooks.values()):
        raise Stop(f"{path} isn't laid out the way Claude Code's settings are, so it needs a look first.")
    return raw, data


def back_up(path, raw):
    """A dated copy. For a project it goes in your own Claude Code folder, so it can't be committed by accident."""
    folder, name = path.parent, path.name
    if path.name == "settings.local.json":
        folder, name = home_dir() / "backups", f"{path.parent.parent.name}-{path.name}"
        folder.mkdir(parents=True, exist_ok=True)
    stamp = f"{datetime.datetime.now():%Y%m%d-%H%M%S}"
    copy, n = folder / f"{name}.backup-{stamp}", 1
    while copy.exists():
        copy, n = folder / f"{name}.backup-{stamp}-{n}", n + 1
    shutil.copy2(path, copy)
    if copy.read_bytes() != raw:
        raise Stop(f"The backup at {copy} doesn't match your settings.")
    return copy


def save(path, raw, data):
    """Write the settings through a temp file, then read them back. Returns the backup's path, if there was one."""
    if (path.read_bytes() if path.exists() else None) != raw:
        raise Stop(f"{path} changed while this was running. Run it again.")
    copy = back_up(path, raw) if raw is not None else None
    old = raw.decode("utf-8-sig") if raw else ""
    indent = re.search(r"^([ \t]+)\S", old, re.M)
    text = json.dumps(data, indent=indent.group(1) if indent else 2, ensure_ascii=False) + "\n"
    if "\r\n" in old:
        text = text.replace("\n", "\r\n")
    target = Path(os.path.realpath(path))               # keep a linked settings file linked
    target.parent.mkdir(parents=True, exist_ok=True)
    handle, temp = tempfile.mkstemp(prefix=".guards-", dir=str(target.parent))
    try:
        with os.fdopen(handle, "wb") as fh:
            fh.write(text.encode("utf-8"))
        if target.exists():
            shutil.copymode(target, temp)
        os.replace(temp, target)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)
    if json.loads(path.read_bytes().decode("utf-8")) != data:
        raise Stop(f"{path} didn't read back the way it was written. Your copy from before is at {copy}.")
    return copy


# ------------------------------------------------------------------------------- our entries in it

def entry_for(guard, seconds, alongside):
    entry = {"type": "command", "command": python_path(),
             "args": ["-I", "-c", LAUNCH, str(bin_dir() / script_name(guard))], "timeout": seconds}
    if alongside:
        entry["async"] = True
    return entry


def python_path():
    """The Python to write into settings: this one, by a name that survives updates where there is one."""
    exe = getattr(sys, "_base_executable", None) or sys.executable      # outside any virtual environment
    for name in ("python3", "python"):
        found = shutil.which(name)
        if found and sys.prefix == sys.base_prefix:
            try:
                if os.path.samefile(found, exe):
                    return os.path.abspath(found)
            except OSError:
                pass
    return os.path.abspath(exe)


def guard_of(entry):
    """Which of our guards an entry belongs to, or None when it isn't ours."""
    args = entry.get("args") if isinstance(entry, dict) else None
    for arg in args if isinstance(args, list) else []:
        for guard in GUARDS:
            if str(arg).replace("\\", "/").endswith(f"/guardrails/bin/{script_name(guard)}"):
                return guard
    return None


def entries(data):
    """(event, matcher, entry, guard) for each of our entries in some settings."""
    for event, groups in data.get("hooks", {}).items():
        for group in groups:
            for entry in group.get("hooks", []):
                guard = guard_of(entry)
                if guard:
                    yield event, group.get("matcher", ""), entry, guard


def wanted(guard):
    return [(event, matcher, entry_for(guard, seconds, alongside), guard)
            for event, matcher, seconds, alongside in GUARDS[guard]["hooks"]]


def take_out(data, names):
    """Remove our entries for these guards, and any group, event or hooks block that only held them."""
    for event in list(data.get("hooks", {})):
        groups = data["hooks"][event]
        for group in list(groups):
            kept = [e for e in group.get("hooks", []) if guard_of(e) not in names]
            if len(kept) != len(group.get("hooks", [])):
                group["hooks"] = kept
                if not kept:
                    groups.remove(group)
                    if not groups:
                        del data["hooks"][event]
                        if not data["hooks"]:
                            del data["hooks"]


def put_in(data, guard):
    for event, matcher, entry, _ in wanted(guard):
        group = {"matcher": matcher} if matcher else {}
        group["hooks"] = [entry]
        data.setdefault("hooks", {}).setdefault(event, []).append(group)


# ------------------------------------------------------------------------------- our files

def places_file():
    return home_dir() / "places.json"


def places():
    """Every settings file the guards have been added to, so `off` knows when the scripts are no longer needed."""
    try:
        listed = json.loads(places_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        listed = []
    return [Path(p) for p in listed if isinstance(p, str)] if isinstance(listed, list) else []


def copy_scripts(names):
    bin_dir().mkdir(parents=True, exist_ok=True)
    for name in SHARED + tuple(script_name(g) for g in names):
        temp = bin_dir() / (name + ".new")
        shutil.copyfile(HERE / name, temp)
        os.replace(temp, bin_dir() / name)


def still_used():
    for path in {*places(), config_dir() / "settings.json"}:
        try:
            if any(True for _ in entries(load(path)[1])):
                return True
        except (Stop, OSError):
            return True                                 # can't tell, so leave the scripts alone
    return False


def remove_files():
    for folder in (bin_dir(), home_dir() / "state"):
        shutil.rmtree(folder, ignore_errors=True)
    for file in (places_file(), home_dir() / "errors.log"):
        if file.exists():
            file.unlink()
    if home_dir().is_dir() and not any(home_dir().iterdir()):
        home_dir().rmdir()


# ------------------------------------------------------------------------------- the commands

def cmd_list(_args):
    for name, guard in GUARDS.items():
        print(f"{name}\n  What it does: {guard['does']}\n  What it costs: {guard['cost']}\n")
    print("None of these is a security boundary. They catch honest mistakes. A guard that breaks lets the work go ahead.")


def check_names(names, allow_all=False):
    if allow_all and names == ["all"]:
        return list(GUARDS)
    unknown = [n for n in names if n not in GUARDS]
    if unknown or not names:
        what = f"There's no guard called {', '.join(unknown)}." if unknown else "Name the guards you want."
        raise Stop(f"{what} Pick from: {', '.join(GUARDS)}.")
    return list(dict.fromkeys(names))


def cmd_on(args):
    names = check_names(args.names)
    path = settings_path(args.project)
    raw, data = load(path)
    copy_scripts(names)
    if str(path) not in map(str, places()):
        places_file().write_text(json.dumps([*map(str, places()), str(path)], indent=2), encoding="utf-8")
    stale = [n for n in names if [e for e in entries(data) if e[3] == n] != wanted(n)]
    if not stale:
        print(f"Already on in {path}: {', '.join(names)}. Their scripts are up to date.")
        return
    take_out(data, stale)
    for name in stale:
        put_in(data, name)
    copy = save(path, raw, data)
    print(f"Switched on in {path}: {', '.join(stale)}.")
    print(f"Your settings from before are at {copy}." if copy else "There was no settings file before, so there's no backup.")
    print("Next: run prove. Open chats usually pick the change up by themselves. If one doesn't, restart it.")


def cmd_off(args):
    names = check_names(args.names, allow_all=True)
    path = settings_path(args.project)
    raw, data = load(path)
    on = list(dict.fromkeys(e[3] for e in entries(data) if e[3] in names))
    if on:
        take_out(data, on)
        copy = save(path, raw, data)
        print(f"Switched off in {path}: {', '.join(on)}.\nYour settings from before are at {copy}.")
    else:
        print(f"None of those were on in {path}.")
    if not still_used() and home_dir().is_dir():
        remove_files()
        print("No guard is on anywhere now, so their scripts and notes were removed too.")


def cmd_status(args):
    path = settings_path(args.project)
    _, data = load(path)
    on = {}
    for event, _matcher, entry, guard in entries(data):
        on.setdefault(guard, []).append((event, entry))
    print(f"Settings file: {path}")
    for guard in GUARDS:
        print(f"  {guard:<14}{'ON' if guard in on else 'off'}")
    notes = []
    if data.get("disableAllHooks"):
        notes.append("disableAllHooks is set to true here, so no guard will run.")
    for guard, found in on.items():
        for _event, entry in found[:1]:
            if not Path(entry["args"][-1]).is_file():
                notes.append(f"{guard}: its script is missing. Switch it on again to put it back.")
            if not shutil.which(str(entry.get("command"))):
                notes.append(f"{guard}: the Python it was set up with is gone. Switch it on again.")
        if len(found) != len(GUARDS[guard]["hooks"]):
            notes.append(f"{guard}: only part of it is there. Switch it on again.")
    log = home_dir() / "errors.log"
    if log.is_file():
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
        notes.append(f"{len(lines)} guard error(s) logged in {log}. The last: {lines[-1] if lines else 'none'}")
    for note in notes:
        print(f"  Look at: {note}")


# ------------------------------------------------------------------------------- proving they work

class Rehearsal:
    """A temp folder with its own Claude Code folder, where the exact installed command can be run safely."""

    def __init__(self, temp, found):
        self.root, self.found = Path(temp), found       # found: event -> installed entry
        self.work = self.root / "work"
        self.work.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(CLAUDE_CONFIG_DIR=str(self.root / "config"), CLAUDE_PROJECT_DIR=str(self.work))

    def fire(self, event, **fields):
        """What the guard says to one event: its answer, or None when it lets the work through."""
        entry = self.found[event]
        payload = {"session_id": "prove", "prompt_id": "prove", "cwd": str(self.work), "hook_event_name": event, **fields}
        p = subprocess.run([entry["command"], *entry["args"]], input=json.dumps(payload).encode("utf-8"), cwd=str(self.work),
                           env=self.env, capture_output=True, timeout=60)
        if p.returncode:
            raise AssertionError(p.stderr.decode("utf-8", "replace").strip()[:300] or f"it exited with {p.returncode}")
        return json.loads(p.stdout.decode("utf-8")) if p.stdout.strip() else None

    def shell(self, command):
        return self.fire("PreToolUse", tool_name="Bash", tool_input={"command": command})

    def git(self, *args):
        subprocess.run(["git", *args], cwd=str(self.work), env=self.env, check=True, capture_output=True)


def expect(ok, what):
    if not ok:
        raise AssertionError(what)


def prove_danger(r):
    expect(r.shell("git push --force origin main"), "it let a force push through")
    expect(not r.shell("git push origin main"), "it stopped an ordinary push")
    return "stopped a force push, let an ordinary push through"


def prove_secret(r):
    if not shutil.which("git"):
        return None
    r.git("init", "-q")
    note = r.work / "settings.txt"
    key = "ghp" + "_" + "a1B2c3D4e5" * 4                # made up, and joined here so no key-shaped text sits in this file
    note.write_text(f"token: {key}\n", encoding="utf-8")
    r.git("add", "settings.txt")
    answer = r.shell("git commit -m test")
    expect(answer, "it let a commit with a made-up key through")
    expect(key not in json.dumps(answer), "it showed the key")
    note.write_text("token: read it from the environment\n", encoding="utf-8")
    r.git("add", "settings.txt")
    expect(not r.shell("git commit -m test"), "it stopped a clean commit")
    return "stopped a commit holding a made-up key, let a clean commit through"


def prove_read(r):
    file = r.work / "notes.txt"
    file.write_text("one\ntwo\n", encoding="utf-8")
    asked = {"tool_name": "Read", "tool_input": {"file_path": str(file)}}
    expect(not r.fire("PreToolUse", **asked), "it stopped a first read")
    r.fire("PostToolUse", **asked, tool_response={"type": "text", "file": {
        "filePath": str(file), "content": "one\ntwo\n", "numLines": 3, "startLine": 1, "totalLines": 3}})
    expect(r.fire("PreToolUse", **asked), "it let a needless reread through")
    r.fire("SessionStart", source="compact")
    expect(not r.fire("PreToolUse", **asked), "it stopped a read after the chat was compacted")
    return "stopped a needless reread, let a first read and one after a compact through"


def prove_proof(r):
    chat = r.root / "chat.jsonl"
    rows = [{"type": "user", "message": {"content": "hi"}}]

    def reply(prompt):
        chat.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        return r.fire("Stop", prompt_id=prompt, transcript_path=str(chat), stop_hook_active=False,
                      last_assistant_message="It's pushed to main.")
    expect(reply("one"), "it let a claim with nothing behind it through")
    expect(not reply("one"), "it sent the same turn back twice")
    rows.append({"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": "t1", "name": "Bash", "input": {"command": "git push"}}]}})
    rows.append({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}})
    expect(not reply("two"), "it sent back a claim that was true")
    return "sent back an unproven claim once, let a proven one through"


def prove_loop(r):
    call = {"tool_name": "Bash", "tool_input": {"command": "make chairs"}}
    said = [bool(r.fire("PostToolUseFailure", **call, error="Exit code 1")) for _ in range(3)]
    expect(said == [False, False, True], "it didn't speak on the third failure, or spoke too soon")
    r.fire("PostToolUse", **call, tool_response={})
    expect(not r.fire("PostToolUseFailure", **call, error="Exit code 1"), "a success didn't start the count again")
    return "spoke on the third failure in a row, and a success started the count again"


PROOFS = {"secret-guard": prove_secret, "danger-guard": prove_danger, "read-once": prove_read, "proof-guard": prove_proof,
          "loop-breaker": prove_loop}


def cmd_prove(args):
    path = settings_path(args.project)
    _, data = load(path)
    names = check_names(args.names) if args.names else [g for g in GUARDS if any(e[3] == g for e in entries(data))]
    if not names:
        raise Stop(f"No guard is on in {path}, so there's nothing to prove.")
    failed = False
    for name in names:
        found = {event: entry for event, _matcher, entry, guard in entries(data) if guard == name}
        with tempfile.TemporaryDirectory(prefix="guards-prove-", ignore_cleanup_errors=True) if sys.version_info >= (3, 10) \
                else tempfile.TemporaryDirectory(prefix="guards-prove-") as temp:
            try:
                expect(found, "it isn't switched on here")
                result = PROOFS[name](Rehearsal(temp, found))
                print(f"{name:<14}WORKS    {result}" if result else f"{name:<14}SKIPPED  git isn't installed")
            except Exception as exc:
                failed = True
                detail = str(exc) if isinstance(exc, AssertionError) else type(exc).__name__
                print(f"{name:<14}FAILED   {detail}")
    print("\nThis ran the exact commands in your settings on made-up examples in a temp folder. To see one fire in a real "
          "chat,\nask Claude to run:  git push --force guard-test-no-such-remote\nThat remote doesn't exist, so nothing "
          "happens either way. With danger-guard on, Claude is told no.")
    return 1 if failed else 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Switch Claude Code guards on and off.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, run, about in (("list", cmd_list, "what each guard does"), ("on", cmd_on, "switch on the ones you name"),
                             ("off", cmd_off, "switch some off, or all"), ("status", cmd_status, "what's on"),
                             ("prove", cmd_prove, "test the ones that are on")):
        sub = commands.add_parser(name, help=about)
        sub.set_defaults(run=run)
        if name in ("on", "off", "prove"):
            sub.add_argument("names", nargs="*", metavar="guard")
        if name != "list":
            sub.add_argument("--project", metavar="FOLDER", help="use this project's private settings file")
    args = parser.parse_args()
    try:
        return args.run(args) or 0
    except Stop as problem:
        print(f"{problem} Nothing was changed.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
