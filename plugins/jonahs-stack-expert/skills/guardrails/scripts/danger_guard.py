"""danger-guard: stops a handful of commands that destroy work, and says what to do instead.

Runs before every Bash or PowerShell call. It looks at what the command would run, so a commit message or an echo
that only mentions "rm -rf /" goes straight through. See references/GUARDS.md for the full list and the gaps.
"""
import os
import posixpath
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from command_reader import GitStep, is_computed, native, resolve, short_flags, steps, with_folders  # noqa: E402
from guard_common import deny, run, text_field  # noqa: E402

POSIX_SYSTEM = {"/bin", "/boot", "/dev", "/etc", "/home", "/lib", "/lib64", "/media", "/mnt", "/opt", "/private",
                "/private/etc", "/private/tmp", "/private/var", "/proc", "/root", "/sbin", "/srv", "/sys", "/tmp", "/usr",
                "/usr/bin", "/usr/lib", "/usr/local", "/usr/share", "/var", "/var/lib", "/var/log", "/applications",
                "/library", "/system", "/users", "/volumes"}
WINDOWS_SYSTEM = {"/windows", "/windows/system32", "/program files", "/program files (x86)", "/programdata", "/users"}
PERSONAL = {"documents", "desktop", "downloads", "pictures", "movies", "videos", "music", "library", "appdata", "onedrive",
            ".ssh", ".claude", ".config", ".gnupg", ".aws"}

GET_PROCESS = {"get-process", "gps", "ps"}
STOP_PROCESS = {"stop-process", "spps", "kill"}
LIST_FILES = {"get-childitem", "gci", "ls", "dir"}
REMOVE_ITEM = {"remove-item", "ri", "rm", "rmdir", "rd", "del", "erase"}
PS_VALUE_OPTIONS = ("-path", "-literalpath", "-filter", "-include", "-exclude", "-erroraction", "-ea", "-depth")


# ------------------------------------------------------------------------------- git

def check_git(step, here):
    git = GitStep(step, here)
    args, flags = git.args, short_flags(git.args)
    plain = [a for a in args if not a.startswith("-")]
    everything = any(a in (".", "./", ":/", "*") for a in plain)

    if git.sub == "push" and "--dry-run" not in args and "n" not in flags:
        if "--force" in args or "--mirror" in args or "f" in flags or any(a.startswith("+") for a in plain):
            return ("a force push replaces what's on the remote, including work other people pushed",
                    "use `git push --force-with-lease`, which refuses if the remote has commits you haven't seen, or "
                    "pull first and push normally")
    if git.sub == "reset" and "--hard" in args:
        return ("a hard reset throws away every edit that isn't committed",
                "commit the current work to a spare branch first, or use `git reset --keep`, which refuses rather than "
                "lose edits. To bring back one file, name it: `git restore <file>`")
    if (git.sub in ("checkout", "switch") and ("f" in flags or "--force" in args or "--discard-changes" in args)
            or git.sub == "checkout" and everything):
        return ("this throws away every uncommitted edit in the folder", "commit first, or name the one file to bring back")
    if git.sub == "restore" and everything and not (
            ("--staged" in args or "S" in flags) and "--worktree" not in args and "W" not in flags):
        return ("this throws away every uncommitted edit in the folder", "commit first, or name the one file to bring back")
    if git.sub == "clean" and ("f" in flags or "--force" in args) and "n" not in flags and "--dry-run" not in args:
        named = [a for i, a in enumerate(args) if not a.startswith("-") and args[i - 1:i] not in (["-e"], ["--exclude"])]
        if not named or everything:
            return ("git clean deletes files git has never saved, so nothing can bring them back",
                    "run `git clean -n` to list them, then delete the ones you mean by name")
    if git.sub == "stash" and args[:1] not in (["list"], ["show"]):
        return ("a stash hides work in a pile every branch and worktree of this repo shares, where it's easy to lose or "
                "to pop onto the wrong branch", "commit to a branch, even as a rough draft: `git switch -c wip` then commit")
    if "--autostash" in args or any(s.lower() in ("rebase.autostash=true", "merge.autostash=true") for s in git.settings):
        return "autostash stashes uncommitted work behind the scenes", "commit first, then pull or rebase"
    return None


# ------------------------------------------------------------------------------- deleting folders

def _same_or_above(folder, other):
    """True when `folder` is `other`, or one of the folders that hold it."""
    for tidy in (os.path.normpath, os.path.realpath):
        a, b = (os.path.normcase(tidy(p)).rstrip("/\\") for p in (folder, other))
        if b == a or b.startswith(a + os.sep):
            return True
    return False


def too_broad(word, here, project):
    """Plain words for why deleting `word` would reach too far, or None when it looks like an ordinary target."""
    word = word.replace("\\", "/")
    if not word or ":?" in word:
        return None                             # ${VAR:?} stops by itself when VAR is empty
    tidy = word.rstrip("/")
    parts = tidy.split("/")
    while parts and "*" in parts[-1] and not re.search(r"\w", parts[-1]):      # build/* means everything in build
        parts.pop()
    folder = "/".join(parts) or ("/" if word.startswith("/") else ".")
    if re.fullmatch(r"(\$\w+(:\w+)?|\$\{[^}]*\}|\$\(.*\)|%\w+%)", folder) and folder != word:
        if resolve(folder, here) is None:
            return f"if `{folder}` is empty, that means everything from the top of the disk"
    if is_computed(folder) and resolve(folder, here) is None:
        return None
    if re.fullmatch(r"[A-Za-z]:", folder):
        return "that's a whole drive"
    if folder in (".", "..") and here is None:
        return "there's no telling which folder that is"
    absolute = folder.startswith("/") or re.match(r"^[A-Za-z]:/", folder)       # on any system, not just this one
    spelled = posixpath.normpath(native(folder)) if absolute else ""
    full = resolve(folder, here)
    if full is None:
        return None
    for path in (spelled, full.replace("\\", "/")):
        drive, rest = re.match(r"^([A-Za-z]:)?(.*)$", path.lower(), re.S).groups()
        rest = rest.rstrip("/")
        if path and not rest:
            return "that's a whole drive"
        if rest in (WINDOWS_SYSTEM if drive else POSIX_SYSTEM):
            return "that's a system folder"
    home = str(Path.home())
    if _same_or_above(full, home):
        return "that's the home folder, or a folder that holds it"
    if _same_or_above(os.path.dirname(full), home) and _same_or_above(home, os.path.dirname(full)) \
            and os.path.basename(full).lower() in PERSONAL:
        return "that's one of the person's own main folders"
    if _same_or_above(full, project):
        return "that's the whole project, or a folder that holds it"
    if os.path.basename(full).lower() == ".git" and os.path.dirname(full) in (
            os.path.normpath(project), os.path.normpath(here or project)):
        return "that's the project's whole git history"
    return None


def _ps_parts(args):
    """PowerShell words split into (option names, values by option, plain values). Commas split lists."""
    options, values, plain, taking = set(), {}, [], ""
    for arg in args:
        if re.match(r"^-[A-Za-z]", arg):
            name, _, value = arg.lower().partition(":")
            options.add(name)
            taking = next((o for o in PS_VALUE_OPTIONS if len(name) > 2 and o.startswith(name)), "")
            if not value:
                continue
            arg = value
        for piece in arg.split(","):
            if piece:
                (values.setdefault(taking, []) if taking else plain).append(piece)
        if not arg.endswith(","):
            taking = ""
    return options, values, plain


def _listed(step):
    """What a Get-ChildItem or ls step lists, or None when it's narrowed down by a name."""
    options, values, plain = _ps_parts(step.args)
    if "-filter" in values or "-include" in values or len(plain) > 1:
        return None
    return (values.get("-path", []) + values.get("-literalpath", []) + plain) or ["."]


def _found(step):
    """Where a find step starts, or None when a name, age or size narrows it down."""
    starts, args = [], step.args
    while args and not args[0].startswith(("-", "!", "(")):
        starts, args = starts + [args[0]], args[1:]
    narrow = ("name", "path", "regex", "newer", "time", "min", "size", "empty", "user", "perm")
    if any(a.startswith("-") and a.endswith(narrow) and args[i + 1:i + 2] != ["*"] for i, a in enumerate(args)):
        return None
    return starts or ["."]


def delete_targets(step, pipeline, shell):
    """The folders a step would delete with everything in them. Empty for any other command."""
    args, low = step.args, [a.lower() for a in step.args]
    if step.name == "find":
        deletes = "-delete" in args or any(a in ("-exec", "-execdir", "-ok") and args[i + 1:i + 2] == ["rm"]
                                           for i, a in enumerate(args))
        return (_found(step) or []) if deletes else []
    if step.name == "xargs":
        if "rm" not in args or not {"r", "R"} & short_flags(args[args.index("rm"):]):
            return []
        source = next((s for s in reversed(pipeline) if s.name in ("find", "ls")), None)
        narrowed = any(s.name in ("grep", "egrep", "rg", "awk", "head", "tail") for s in pipeline)
        return [] if source is None or narrowed else (_found if source.name == "find" else _listed)(source) or []
    if step.name == "rm" and shell != "powershell":
        if "--recursive" not in args and not {"r", "R"} & short_flags(args):
            return []
        return [a for i, a in enumerate(args) if not a.startswith("-") or "--" in args[:i]]
    if step.name in ("rd", "rmdir", "del", "erase") and ("/s" in low or "//s" in low):
        return [a for a in args if not re.match(r"^//?[a-z]$", a, re.I)]
    if step.name in REMOVE_ITEM and (shell == "powershell" or step.name == "remove-item"):
        options, values, plain = _ps_parts(args)
        if "-whatif" in options or "-include" in values or "-filter" in values:
            return []
        source = next((s for s in reversed(pipeline) if s.name in LIST_FILES), None)
        if source is not None and not any(s.name in ("where-object", "where", "?", "select-object") for s in pipeline):
            return _listed(source) or []
        if any(len(o) > 1 and "-recurse".startswith(o) for o in options):
            return values.get("-path", []) + values.get("-literalpath", []) + plain
    return []


def check_delete(step, pipeline, here, project, shell):
    for target in delete_targets(step, pipeline, shell):
        why = too_broad(target, here, project)
        if why:
            return (f"this deletes `{target}` and everything inside it, and {why}",
                    "name the exact folder that should go, such as `rm -rf ./dist`. If the path holds a variable, write "
                    "`${NAME:?}` so an empty one stops the command")
    return None


# ------------------------------------------------------------------------------- stopping programs

def _by_name(found):
    """True when these steps pick out programs by name: pgrep, pidof, or ps searched with grep."""
    names = [s.name for s in found]
    for s in found:
        if s.name == "pidof" or s.name == "pgrep" and "P" not in short_flags(s.args):
            return True
    return "ps" in names and bool({"grep", "egrep", "awk", "rg"} & set(names))


def check_kill(step, pipeline, shell):
    args, low = step.args, [a.lower() for a in step.args]
    answer = ("this stops every program with that name, including ones other chats and the person are using",
              "stop the one you started by its process number. Find it from its port (`lsof -ti :3000`, or "
              "`Get-NetTCPConnection -LocalPort 3000` on Windows) or note the number when you start it")
    if step.name in ("pkill", "killall"):
        return answer if args and "P" not in short_flags(args) and "--parent" not in args else None
    if step.name == "taskkill":
        options = [re.sub(r"^(//?|-)", "/", a) for a in low]
        return answer if "/im" in options or any("imagename" in a or "windowtitle" in a for a in low) else None
    if step.name == "wmic" and "process" in low and {"delete", "terminate"} & set(low):
        return None if "processid" in " ".join(low) else answer
    if step.name == "xargs" and "kill" in args:
        return answer if _by_name(pipeline) else None
    if step.name == "kill" and shell != "powershell":
        if "-1" in args[1:]:
            return "`kill` with -1 stops every program you own", answer[1]
        inner = [s for a in args for text in re.findall(r"\$\((.*)\)", a, re.S) for s in steps(text, "bash")]
        return answer if _by_name(inner) else None
    if step.name in STOP_PROCESS or step.name == ".kill":
        options = {a for a in low if re.match(r"^-[a-z]", a)}
        if any(len(o) > 1 and "-name".startswith(o) for o in options):
            return answer
        by_id = any(len(o) > 1 and "-id".startswith(o) for o in options) or any(a.isdigit() for a in low)
        if by_id and "$_" not in " ".join(low):
            return None
        source = next((s for s in reversed(pipeline) if s.name in GET_PROCESS), None)
        if source and not any(a.isdigit() or a.lower() == "-id" for a in source.args):
            return answer
    return None


# ------------------------------------------------------------------------------- putting it together

def decide(payload):
    command = text_field(payload, "tool_input", "command")
    if not command:
        return None
    shell = "powershell" if payload.get("tool_name") == "PowerShell" else "bash"
    cwd = text_field(payload, "cwd") or os.getcwd()
    project = os.environ.get("CLAUDE_PROJECT_DIR") or cwd
    pipeline = []                               # the steps feeding the current one through |
    for step, here in with_folders(steps(command, shell), cwd):
        if step.joined_by not in ("|", "{", "}", "(", ")"):
            pipeline = []
        problem = (check_git(step, here) if step.name == "git" else
                   check_delete(step, pipeline, here, project, shell) or check_kill(step, pipeline, shell))
        if problem:
            what, instead = problem
            return deny(f"danger-guard stopped this command: {what}. Instead: {instead}. Don't try another spelling of the "
                        "same thing. If the person really does want it, they can run it themselves by typing ! and then the "
                        "command.")
        pipeline.append(step)
    return None


if __name__ == "__main__":
    run("danger-guard", decide)
