"""secret-guard: stops a `git commit` when a line it would add looks like a live key or password.

It works out what the commit would hold by replaying the command's own `git add` on a throwaway copy of git's index,
in a temp folder. Your repo, its index and its history aren't touched. Only added lines count, so a key that's already
in your history won't block every commit after it.

It never prints the value, or any part of it. You get the file, the line, the kind of key and a short id.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from command_reader import GitStep, is_computed, short_flags, steps, with_folders  # noqa: E402
from guard_common import deny, run, text_field  # noqa: E402

TIME_BUDGET = 20            # seconds for all the git work; after that it judges what it has seen
MAX_LINE = 20_000           # one minified line can be megabytes long
ALLOW_FILE = ".secret-guard-allow"

# ------------------------------------------------------------------------------- what a key looks like

SHAPES = [(kind, re.compile(r"(?<![A-Za-z0-9])" + pattern)) for kind, pattern in (
    ("an Anthropic key", r"sk-ant-[\w-]{20,}"),
    ("an API key that starts with sk-", r"sk-(?=[\w-]*\d)(?=[\w-]*[a-z])(?=[\w-]*[A-Z])[\w-]{20,}"),
    ("a GitHub token", r"(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_\w{50,})"),
    ("a GitLab token", r"glpat-[\w-]{20,}"),
    ("a Slack token", r"xox[abeoprs]-[\w-]{20,}"),
    ("a Slack webhook", r"hooks\.slack\.com/services/T\w+/B\w+/\w{20,}"),
    ("an AWS access key", r"(?:AKIA|ASIA)[0-9A-Z]{16}(?![0-9A-Z])"),
    ("a Google API key", r"AIza[\w-]{35}"),
    ("a live Stripe key", r"[sr]k_live_[A-Za-z0-9]{16,}"),
    ("an npm token", r"npm_[A-Za-z0-9]{36}"),
    ("a SendGrid key", r"SG\.[\w-]{16,}\.[\w-]{16,}"),
    ("a Hugging Face token", r"hf_[A-Za-z0-9]{30,}"),
    ("a DigitalOcean token", r"do[opr]_v1_[a-f0-9]{64}"),
    ("a Shopify token", r"shp(?:at|ca|pa|ss)_[a-fA-F0-9]{32}"),
    ("a Telegram bot token", r"\d{8,10}:AA[\w-]{33}"),
)] + [("a private key", re.compile(r"-{5}BEGIN (?:[A-Z]+ )*PRIVATE KEY(?: BLOCK)?-{5}(?=\s*$|\s*(?:\\r)?(?:\\n)?[A-Za-z0-9+/]{16})"))]

NAMED = re.compile(r"""(?:secret|token|passw(?:or)?d|api[_-]?key|access[_-]?key|private[_-]?key|credential)[\w.-]{0,30}
                       ["']?\s*(?:=>|:=|[:=])\s*["']?([A-Za-z0-9+/_=.~-]{20,})""", re.I | re.X)
LOGIN_URL = re.compile(r"[a-z][a-z0-9+.-]{1,20}://([^\s:/@'\"]{1,80}):([^\s/@'\"]{8,200})@([\w.-]+)", re.I)
PLACEHOLDER = re.compile(r"example|sample|placeholder|change.?me|replace|your[_-]|dummy|fake|redacted|insert|xxxx|\.\.\.|"
                         r"123456|abcdef|(.)\1{5}", re.I)


def looks_random(value):
    """True for text that jumps between letters, capitals and digits the way a generated key does. Words don't."""
    if re.fullmatch(r"[A-Za-z_]\w{0,30}(\.[A-Za-z_]\w{0,30})+", value):
        return False                                # shop.settings.v2 is a name in code
    kinds = ["d" if c.isdigit() else "u" if c.isupper() else "l" for c in value if c.isalnum()]
    if len(kinds) < 18 or "d" not in kinds or len(set(value)) < 10:
        return False
    return sum(a != b for a, b in zip(kinds, kinds[1:])) / len(kinds) > 0.28


def find_secrets(line):
    """(kind, value) for everything in one line that looks like a live key."""
    found = []
    for kind, shape in SHAPES:
        for m in shape.finditer(line):
            if not PLACEHOLDER.search(m.group()) and not any(m.group() in v for _, v in found):
                found.append((kind, m.group()))
    for m in NAMED.finditer(line):
        value = m.group(1)
        if looks_random(value) and not PLACEHOLDER.search(value) and not any(v in value or value in v for _, v in found):
            found.append(("a random-looking value with a secret's name", value))
    for m in LOGIN_URL.finditer(line):
        user, password, host = m.groups()
        local = "." not in host or host.startswith("127.")
        if not (local or password == user or re.search(r"[${}<>%*]", password) or PLACEHOLDER.search(password)):
            found.append(("a web address with a password in it", m.group()))
    return found


def secret_id(value):
    return hashlib.sha256(value.encode("utf-8", "replace")).hexdigest()[:12]


# ------------------------------------------------------------------------------- what the commit would hold

VALUE_LETTERS = "mFCct"
VALUE_WORDS = {"--message", "--file", "--author", "--date", "--template", "--fixup", "--squash", "--trailer", "--cleanup",
               "--reuse-message", "--reedit-message", "--pathspec-from-file"}


def read_commit(args):
    """(option letters and names used, paths named) for a commit's own words."""
    used, paths, i = set(), [], 0
    while i < len(args):
        arg = args[i]
        i += 1
        if arg == "--":
            return used, paths + args[i:]
        if arg.startswith("--"):
            used.add(arg.split("=")[0])
            i += arg in VALUE_WORDS
        elif arg.startswith("-") and len(arg) > 1:
            for at, letter in enumerate(arg[1:], 2):
                used.add(letter)
                if letter in VALUE_LETTERS:         # -m takes the rest of the word, or the next one
                    i += at == len(arg)
                    break
        else:
            paths.append(arg)
    return used, paths


class Rehearsal:
    """A repo's index, copied to a temp folder, where `git add` can be tried without touching the real one."""

    def __init__(self, git, folder, temp, deadline):
        self.git, self.deadline = git, deadline
        self.env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
        self.settings = ["-c", "core.quotepath=false", "-c", "core.fsmonitor=false", "-c", "filter.lfs.process=",
                         "-c", "filter.lfs.clean=cat", "-c", "core.safecrlf=false"]
        places = self.ask(folder, "rev-parse", "--show-toplevel", "--git-path", "index", "--git-path", "objects")
        self.top, index, objects = (places or "").split("\n")[:3] if places else (None, None, None)
        self.unsure = False
        if not self.top:
            return
        # A repo can name its own programs to run on `git add` (clean filters). Rehearsing would run them early,
        # before the person said yes, so in a repo like that we skip the rehearsal and say we're unsure instead.
        programs = self.ask(folder, "config", "--get-regexp", r"^filter\..*\.(clean|process)$") or ""
        # Only the exact "lfs" filter is made harmless by self.settings. A name like filter.lfs.x.clean is a
        # different filter (subsection "lfs.x"), so compare the whole middle part of the key, not its start.
        # Subsection names are case-sensitive (filter.LFS is not filter.lfs), so compare the exact key, as written.
        keys = [line.split(" ", 1)[0] for line in programs.splitlines() if line.strip()]
        self.risky = any(k not in ("filter.lfs.clean", "filter.lfs.process") for k in keys)
        if self.risky:
            self.unsure = True
            return
        index, objects = (os.path.join(folder, p) for p in (index, objects))
        if os.path.exists(index):
            shutil.copy2(index, os.path.join(temp, "index"))
        os.mkdir(os.path.join(temp, "objects"))
        others = [os.path.abspath(objects), self.env.get("GIT_ALTERNATE_OBJECT_DIRECTORIES", "")]
        self.env.update(GIT_INDEX_FILE=os.path.join(temp, "index"), GIT_OBJECT_DIRECTORY=os.path.join(temp, "objects"),
                        GIT_ALTERNATE_OBJECT_DIRECTORIES=os.pathsep.join(filter(None, others)))

    CHANGES_INDEX = {"add", "stage", "rm", "mv", "reset", "restore", "read-tree", "update-index", "checkout", "apply"}

    def ask(self, folder, *args):
        """Run git. Its output, or None when it failed or ran out of time."""
        # In a risky repo the index was never swapped for a copy, so nothing that writes to it may run.
        if args and args[0] in self.CHANGES_INDEX and getattr(self, "risky", False):
            return None
        left = self.deadline - time.monotonic()
        if left <= 0:
            return None
        try:
            p = subprocess.run([self.git, *self.settings, *args], cwd=folder, env=self.env, timeout=left,
                               stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        except (subprocess.TimeoutExpired, OSError):
            return None
        return p.stdout.decode("utf-8", "replace") if p.returncode == 0 else None

    def replay(self, git, folder):
        """Do what an earlier step in the command would do to the index. Only ever changes the copy."""
        if getattr(self, "risky", False):
            return                                  # no copy was made, so there's nothing safe to change
        if self.ask(folder, "rev-parse", "--show-toplevel") != self.top + "\n":
            return                                  # that step is about some other repo
        args, flags = git.args, short_flags(git.args)
        plain = [a for a in args if not a.startswith("-")]
        if git.sub in ("add", "stage") and not ("n" in flags or "--dry-run" in args):
            if any(is_computed(a) or "{" in a for a in plain) or "--pathspec-from-file" in " ".join(args):
                self.unsure = True                  # can't tell which files, so look at all of them
                self.ask(folder, "add", "-A", ":/")
            elif {"p", "i", "e"} & flags or {"--patch", "--interactive", "--edit"} & set(args):
                self.ask(folder, "add", "-u")
            elif self.ask(folder, "add", *args) is None:
                options = [a for a in args if a.startswith("-") and a != "--"]
                for path in plain[:50]:             # one missing file makes git refuse them all, so go one by one
                    self.ask(folder, "add", *options, "--", path)
        elif git.sub == "rm" and plain:
            self.ask(folder, "rm", "-r", "-q", "--cached", "--ignore-unmatch", "--", *plain)
        elif git.sub == "restore" and ("--staged" in args or "S" in flags) and plain:
            self.ask(folder, "reset", "-q", "--", *plain)
        elif git.sub == "reset" and not {"--soft", "--hard", "--keep", "--merge"} & set(args):
            paths = [a for a in plain if a not in ("HEAD", "@")]
            if paths:
                self.ask(folder, "reset", "-q", "--", *paths)
            else:
                self.ask(folder, "read-tree", "HEAD")

    def added_lines(self, folder, paths):
        """(file, line number, text) for each line the commit would add."""
        command = [self.git, *self.settings, "diff", "--cached", "-U0", "-M", "--no-color", "--no-ext-diff", "--no-textconv",
                   "--src-prefix=a/", "--dst-prefix=b/", "--", *paths]
        p = subprocess.Popen(command, cwd=folder, env=self.env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL)
        name, number, old, new = "?", 0, 0, 0
        try:
            for raw in p.stdout:
                if time.monotonic() > self.deadline:
                    return
                line = raw[:MAX_LINE].decode("utf-8", "replace").rstrip("\r\n")
                if new and line.startswith("+"):
                    yield name, number, line[1:]
                    number, new = number + 1, new - 1
                elif old and line.startswith("-"):
                    old -= 1
                elif line.startswith("+++ "):
                    name = re.sub(r'^"?b/|"$', "", line[4:].rstrip("\t"))
                else:
                    m = re.match(r"@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
                    if m:
                        old, number, new = int(m.group(1) or 1), int(m.group(2)), int(m.group(3) or 1)
        finally:
            p.kill()
            p.stdout.close()
            p.wait()


def allowed_ids(top):
    try:
        text = (Path(top) / ALLOW_FILE).read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return set()
    return {line.split("#")[0].strip() for line in text.splitlines()}


def check_commit(git_path, commit, before, folder, deadline):
    """(findings, unsure) for one commit, given the git steps that come before it in the same command."""
    used, paths = read_commit(commit.args)
    if {"--dry-run", "--help", "h"} & used:
        return [], False
    findings = [("the commit message", kind, value) for arg in commit.args for kind, value in find_secrets(arg)]
    temp = tempfile.mkdtemp(prefix="secret-guard-")
    try:
        repo = Rehearsal(git_path, folder, temp, deadline)
        if not repo.top:
            return findings, False
        for git, where in before:
            repo.replay(git, where)
        if any(is_computed(p) for p in paths):
            paths, repo.unsure = [], True
            used.add("a")
        if {"a", "--all", "p", "--patch"} & used:
            repo.ask(folder, "add", "-u", ":/")
        elif paths:
            repo.ask(folder, "add", "-u", "--", *paths)
        only = [] if {"i", "--include"} & used else paths
        for name, number, text in repo.added_lines(folder, only):
            findings += [(f"{name}:{number}", kind, value) for kind, value in find_secrets(text)]
        allowed = allowed_ids(repo.top)
        return [f for f in findings if secret_id(f[2]) not in allowed], repo.unsure
    finally:
        shutil.rmtree(temp, ignore_errors=True)


def message(findings, unsure):
    shown = "; ".join(f"{where} looks like {kind} [id {secret_id(value)}]" for where, kind, value in findings[:5])
    more = f"; and {len(findings) - 5} more" if len(findings) > 5 else ""
    note = (" The command doesn't spell out which files it adds, so every changed file was checked. If the file above isn't "
            "meant to be in this commit, name the files to add.") if unsure else ""
    return (f"secret-guard stopped this commit: {shown}{more}.{note} Don't print the value. Take it out of the file, read it "
            "from an environment variable or a file git ignores, stage the change and commit again. If it has ever been "
            "pushed or shared, tell the person it needs replacing where it was made. If it's a false alarm, ask the person "
            f"first, then add a line with the id and a reason to {ALLOW_FILE} at the top of the repo, like: "
            "0123456789ab  # made-up key in a test.")


def find_git():
    os.environ["NoDefaultCurrentDirectoryInExePath"] = "1"      # on Windows, never run a git.exe sitting in the repo
    return shutil.which("git")


def decide(payload):
    command = text_field(payload, "tool_input", "command")
    if "commit" not in command:
        return None
    cwd = text_field(payload, "cwd") or os.getcwd()
    shell = "powershell" if payload.get("tool_name") == "PowerShell" else "bash"
    before, findings, unsure, git_path = [], [], False, None
    deadline = time.monotonic() + TIME_BUDGET
    for step, here in with_folders(steps(command, shell), cwd):
        if step.name != "git":
            if step.name == "xargs" and "git" in step.args and "add" in step.args:
                before.append((GitStep(_every_file(), cwd), here or cwd))
            continue
        git = GitStep(step, here)
        folder = git.folder or cwd                  # a cd to somewhere unknown is most often inside the same repo
        if git.sub == "commit" and os.path.isdir(folder):
            git_path = git_path or find_git()
            if not git_path:
                return None
            found, guess = check_commit(git_path, git, before, folder, deadline)
            findings, unsure = findings + found, unsure or guess
        elif git.sub and os.path.isdir(folder):
            before.append((git, folder))
    return deny(message(findings, unsure)) if findings else None


def _every_file():
    """Stands in for `... | xargs git add`, where the file names only exist once the command runs."""
    return next(iter(steps("git add '$files'", "bash")))


if __name__ == "__main__":
    run("secret-guard", decide)
