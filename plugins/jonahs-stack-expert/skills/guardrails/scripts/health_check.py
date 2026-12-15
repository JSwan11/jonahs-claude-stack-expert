"""A read-only check of a Claude Code setup. It changes nothing and needs no network.

  python health_check.py                       your own Claude Code folder, plus the folder you're in
  python health_check.py --project FOLDER      your own folder, plus that project
  python health_check.py --plugin FOLDER       also a plugin you're building (repeat for more)

It looks for the problems that fail quietly: a CLAUDE.md too long to help, a skill or agent whose header is broken so
it never loads properly, a hook that points at a file that isn't there, two skills or agents with the same name.

FIX means something is broken. LOOK means it works, but probably not the way you want. It exits with 1 when there's
anything to FIX. It prints file paths and names, never what's inside your files or hook commands.
"""
import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard_common import config_dir  # noqa: E402

CLAUDE_MD_LINES = 200           # the docs suggest staying under this
CLAUDE_MD_CHARS = 40_000        # Claude Code warns at startup above this
LISTING_CHARS = 1_536           # a skill's description and when_to_use are cut off past this in the skill list
SCRIPT = re.compile(r"\.(?:py|sh|bash|zsh|ps1|psm1|js|mjs|cjs|ts|rb|pl|php|bat|cmd|exe)$", re.I)


class Report:
    def __init__(self):
        self.found = []

    def fix(self, where, what):
        self.found.append(("FIX", str(where), what))

    def look(self, where, what):
        self.found.append(("LOOK", str(where), what))


# ------------------------------------------------------------------------------- CLAUDE.md

def check_memory(report, file):
    text = file.read_text(encoding="utf-8", errors="replace")
    lines = len(text.splitlines())
    if len(text) > CLAUDE_MD_CHARS:
        report.look(file, f"{len(text):,} characters. Claude Code warns above {CLAUDE_MD_CHARS:,}, and all of it loads into "
                          "every chat")
    elif lines > CLAUDE_MD_LINES:
        report.look(file, f"{lines} lines. The docs suggest under {CLAUDE_MD_LINES}, since it all loads into every chat")
    prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
    for name in re.findall(r"(?:^|\s)@(~?[\w./\\-]+\.\w+)", prose):
        target = Path(os.path.expanduser(name)) if name.startswith("~") else file.parent / name
        if not target.exists():
            report.look(file, f"imports @{name}, which doesn't exist")


# ------------------------------------------------------------------------------- skill and agent headers

def front_matter(text):
    """(fields, problem). Reads the simple YAML these headers use, and says what a real YAML reader would trip on."""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, "has no header: the first line has to be ---"
    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), None)
    if end is None:
        return {}, "its header never closes with a second ---"
    fields, key, block = {}, None, False
    for number, line in enumerate(lines[1:end], 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in " \t":
            if "\t" in line[:len(line) - len(line.lstrip())]:
                return fields, f"header line {number} is indented with a tab, which YAML doesn't allow"
            if key and block:
                fields[key] = (fields[key] + " " + line.strip()).strip()
            continue
        m = re.match(r"^([A-Za-z][\w-]*)\s*:(?:\s+(.*)|$)", line)
        if not m:
            return fields, f"header line {number} isn't a `name: value` line"
        key, value = m.group(1), (m.group(2) or "").strip()
        block = value[:1] in ("|", ">") or not value
        if value[:1] in ("'", '"'):
            if len(value) < 2 or value[-1] != value[0]:
                return fields, f"header line {number} opens a quote it doesn't close"
            value = value[1:-1]
        elif re.search(r":\s", value):
            return fields, f"header line {number} has a colon and a space inside {key}, which breaks YAML. Put the value " \
                           "in double quotes"
        elif " #" in value:
            value = value.split(" #")[0]
        fields[key] = "" if block else value
    return fields, None


def check_skills(report, folder, seen, scope):
    for skill in sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else ():
        file = skill / "SKILL.md"
        if not file.is_file():
            report.fix(skill, "is in a skills folder but has no SKILL.md, so it never loads")
            continue
        fields, problem = front_matter(file.read_text(encoding="utf-8", errors="replace"))
        if problem:
            report.fix(file, problem)
            continue
        name = fields.get("name") or skill.name
        if not fields.get("description"):
            report.look(file, "has no description, so Claude has less to go on when deciding to use it")
        if len(fields.get("description", "")) + len(fields.get("when_to_use", "")) > LISTING_CHARS:
            report.look(file, f"description and when_to_use are over {LISTING_CHARS:,} characters, so the end gets cut off")
        if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
            report.look(file, f"its name '{name}' should be lowercase letters, numbers and hyphens, 64 at most")
        seen.setdefault(("skill", name), []).append((scope, file))


def check_agents(report, folder, seen, scope):
    for file in sorted(folder.rglob("*.md")) if folder.is_dir() else ():
        fields, problem = front_matter(file.read_text(encoding="utf-8", errors="replace"))
        if problem:
            report.fix(file, problem)
            continue
        for field in ("name", "description"):
            if not fields.get(field):
                report.fix(file, f"has no {field}, and an agent needs one to load")
        name = fields.get("name", "")
        if ":" in name or len(name) > 256:
            report.fix(file, "its name can't hold a colon or run past 256 characters")
        if name:
            seen.setdefault(("agent", name), []).append((scope, file))


def check_duplicates(report, seen):
    for (kind, name), places in sorted(seen.items()):
        scopes = [scope for scope, _ in places]
        for scope in set(scopes):
            if scopes.count(scope) > 1:
                files = " and ".join(str(f) for s, f in places if s == scope)
                report.fix(files, f"two {kind}s are both called '{name}', and only one of them loads")
        shared = [f for s, f in places if not s.startswith("plugin")]
        if len(set(s for s in scopes if not s.startswith("plugin"))) > 1:
            report.look(" and ".join(map(str, shared)), f"the {kind} '{name}' exists in more than one place, and only one "
                                                        "of them is used")


# ------------------------------------------------------------------------------- hooks

def expand(word, project, plugin):
    """The file a word in a hook command names, or None when it holds something that can't be known here."""
    word = word.strip("'\"")
    places = {"CLAUDE_PROJECT_DIR": project, "CLAUDE_PLUGIN_ROOT": plugin, "HOME": Path.home(), "USERPROFILE": Path.home()}
    for name, value in places.items():
        for spelled in (f"${{{name}}}", f"${name}", f"%{name}%", f"$env:{name}"):
            if spelled in word:
                if value is None:
                    return None
                word = word.replace(spelled, str(value))
    if re.search(r"\$|%\w+%", word):
        return None
    if word.startswith("~"):
        word = os.path.expanduser(word)
    m = re.match(r"^/([A-Za-z])/", word) if os.name == "nt" else None
    if m:
        word = f"{m.group(1)}:/{word[3:]}"                  # Git Bash writes C:/ as /c/
    path = Path(word)
    return path if path.is_absolute() else Path(project) / path


def words_in(command):
    """A shell command's words, quotes respected. Good enough to find the script it runs."""
    return [a or b or c for a, b, c in re.findall(r'"([^"]*)"|\'([^\']*)\'|(\S+)', command)]


def check_hooks(report, file, project, plugin=None):
    try:
        data = json.loads(file.read_text(encoding="utf-8-sig"))
    except ValueError:
        report.fix(file, "isn't valid JSON, so Claude Code can't use any setting in it")
        return
    except OSError:
        return
    if not isinstance(data, dict):
        report.fix(file, "should hold one JSON object")
        return
    if data.get("disableAllHooks") is True:
        report.look(file, "has disableAllHooks set to true, so no hook runs")
    hooks = data.get("hooks", {})
    groups = [(event, g) for event, gs in hooks.items() if isinstance(gs, list) for g in gs] if isinstance(hooks, dict) else []
    for event, group in groups:
        for entry in group.get("hooks", []) if isinstance(group, dict) else []:
            if not isinstance(entry, dict) or entry.get("type", "command") != "command":
                continue
            command, args = str(entry.get("command", "")), entry.get("args")
            if isinstance(args, list):
                words = [str(a) for a in args if "\n" not in str(a)]
                program = expand(command, project, plugin)
                if program and ("/" in command or "\\" in command) and not program.exists():
                    report.fix(file, f"a {event} hook runs {program}, which doesn't exist")
                elif "/" not in command and "\\" not in command and not shutil.which(command):
                    report.look(file, f"a {event} hook runs a program called {command}, which isn't on this computer's PATH")
            else:
                words = words_in(command)
            for word in words:
                if SCRIPT.search(word.strip("'\"")):
                    path = expand(word, project, plugin)
                    if path is not None and not path.exists():
                        report.fix(file, f"a {event} hook runs {path}, which doesn't exist")


# ------------------------------------------------------------------------------- putting it together

def main():
    parser = argparse.ArgumentParser(description="A read-only check of a Claude Code setup.")
    parser.add_argument("--project", default=os.getcwd(), help="the project to check (default: this folder)")
    parser.add_argument("--plugin", action="append", default=[], help="a plugin folder to check as well")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    report, seen, user, project = Report(), {}, config_dir(), Path(args.project).resolve()

    for file in (user / "CLAUDE.md", project / "CLAUDE.md", project / ".claude" / "CLAUDE.md", project / "CLAUDE.local.md"):
        if file.is_file():
            check_memory(report, file)
    for scope, base in (("user", user), ("project", project / ".claude")):
        check_skills(report, base / "skills", seen, scope)
        check_agents(report, base / "agents", seen, scope)
        for name in ("settings.json", "settings.local.json"):
            if (base / name).is_file():
                check_hooks(report, base / name, project)
    for number, plugin in enumerate(map(Path, args.plugin)):
        check_skills(report, plugin / "skills", seen, f"plugin{number}")
        check_agents(report, plugin / "agents", seen, f"plugin{number}")
        if (plugin / "hooks" / "hooks.json").is_file():
            check_hooks(report, plugin / "hooks" / "hooks.json", project, plugin.resolve())
    check_duplicates(report, seen)

    fixes = sum(level == "FIX" for level, _, _ in report.found)
    for level, where, what in sorted(report.found, key=lambda f: (f[0] != "FIX", f[1])):
        print(f"{level:<5} {where}: {what}")
    skills = sum(kind == "skill" for kind, _ in seen)
    agents = sum(kind == "agent" for kind, _ in seen)
    print(f"\nChecked {user} and {project}: {skills} skill name(s), {agents} agent name(s).")
    print(f"{fixes} to fix, {len(report.found) - fixes} to look at.")
    return 1 if fixes else 0


if __name__ == "__main__":
    sys.exit(main())
