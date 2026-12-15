"""Reads a shell command well enough to tell what it would run from what it only mentions.

steps("cd site && git push  # rm -rf /", "bash") gives two steps, [cd site] and [git push]. Words inside quotes stay
one word, so a commit message that talks about "git stash" is never mistaken for a stash. Commands inside $( ),
backticks, bash -c "...", powershell -Command "..." and a heredoc fed to a shell are read too.

It isn't a full shell. It doesn't know the value of variables, aliases or functions, and it doesn't open scripts.
"""
import os
import re
from pathlib import Path

SHELLS = {"bash", "sh", "zsh", "dash", "ksh"}
POWERSHELLS = {"powershell", "pwsh"}
MAX_DEPTH = 4

# Words that can come before the real command.
_LEAD_INS = {"then", "do", "else", "elif", "if", "while", "until", "!", "time", "command", "exec", "nohup", "builtin",
             "{", "}", "fi", "done", "return"}
_ASSIGNMENT = re.compile(r"^[A-Za-z_]\w*\+?=")
# Commands that run another command, and which of their options take a value.
_WRAPPERS = {"sudo": ("-u", "-g", "-h", "-p", "-C", "-T", "-U", "-r", "-t"), "doas": ("-u", "-C"), "env": ("-u", "-C"),
             "timeout": ("-s", "-k"), "nice": ("-n",)}


class Step:
    """One command: its words, what joined it to the step before, and any heredoc it was given."""

    def __init__(self, words, joined_by, writes_file=False, level=0):
        self.joined_by = joined_by              # "", ";", "&&", "||", "|", "&", "(" ...
        self.level = level                      # how many brackets or inner shells deep it runs
        self.writes_file = writes_file          # has a > or >> to something other than /dev/null
        self.heredoc = ""
        self.words = _strip_lead_ins(words)
        self.name = command_name(self.words[0]) if self.words else ""
        self.args = self.words[1:]


def command_name(word):
    name = re.split(r"[/\\]", word)[-1].lower()
    return re.sub(r"\.(exe|cmd|bat)$", "", name)


def _strip_lead_ins(words):
    """Drop `sudo`, `FOO=bar`, `env`, `then`, `timeout 10` and friends, so words[0] is the real command."""
    words = list(words)
    while words:
        name = command_name(words[0])
        if words[0] in _LEAD_INS or _ASSIGNMENT.match(words[0]):
            words.pop(0)
        elif len(words) > 2 and words[0].startswith("$") and words[1] == "=":       # PowerShell: $x = command
            del words[:2]
        elif name in _WRAPPERS and len(words) > 1:
            words.pop(0)
            while words and words[0].startswith("-"):
                if words.pop(0) in _WRAPPERS[name] and words:
                    words.pop(0)
            if name == "timeout" and words:
                words.pop(0)
        else:
            break
    return words


# ------------------------------------------------------------------------------- splitting one command line

def _closing(text, i, opener, closer):
    """Index just past the bracket that closes the one opened before text[i]. Quotes are respected."""
    depth, quote, n = 1, "", len(text)
    while i < n:
        c = text[i]
        if quote:
            if c == "\\" and quote == '"':
                i += 1
            elif c == quote:
                quote = ""
        elif c in "'\"":
            quote = c
        elif c == "\\":
            i += 1
        elif c == opener:
            depth += 1
        elif c == closer:
            depth -= 1
            if not depth:
                return i + 1
        i += 1
    return n


class _Reader:
    def __init__(self, text, shell, level):
        self.text, self.ps, self.level = text, shell == "powershell", level
        self.escape = {"powershell": "`", "cmd": "^"}.get(shell, "\\")
        self.steps, self.inner = [], []         # inner: command text found inside $( ) and backticks
        self.words, self.word, self.has_word = [], [], False
        self.joined_by, self.writes_file = "", False
        self.redirect = ""                      # set while the next word is a file name, not an argument
        self.waiting = []                       # heredocs whose text starts on the next line

    def end_word(self):
        if self.has_word:
            word = "".join(self.word)
            if self.redirect:
                if self.redirect == "<<":
                    self.waiting.append((len(self.steps), word))
                elif ">" in self.redirect and word.lower() not in ("/dev/null", "$null", "nul") and word[:1] != "&":
                    self.writes_file = True
                self.redirect = ""
            else:
                self.words.append(word)
        self.word, self.has_word = [], False

    def end_step(self, joiner):
        self.end_word()
        self.redirect = ""
        if self.words or self.writes_file or any(at == len(self.steps) for at, _ in self.waiting):
            self.steps.append(Step(self.words, self.joined_by, self.writes_file, self.level))
            self.joined_by = joiner
        elif joiner not in ("\n", ";"):
            self.joined_by = joiner
        self.words, self.writes_file = [], False

    def add(self, piece):
        self.word.append(piece)
        self.has_word = True

    def read_heredocs(self, i):
        """i is just past a newline. Takes each waiting heredoc's text off the input."""
        for at, marker in self.waiting:
            marker = marker.lstrip("-")
            lines = []
            while i < len(self.text):
                end = self.text.find("\n", i)
                end = len(self.text) if end < 0 else end
                line, i = self.text[i:end], end + 1
                if line.strip() == marker:
                    break
                lines.append(line)
            if at < len(self.steps):
                self.steps[at].heredoc += "\n".join(lines)
        self.waiting = []
        return i

    def substitution(self, i):
        """i is at $( . Remembers what's inside, and keeps the text in the word so callers can see it's computed."""
        end = _closing(self.text, i + 2, "(", ")")
        self.inner.append(self.text[i + 2:end - 1])
        self.add(self.text[i:end])
        return end

    def backticks(self, i):
        end = self.text.find("`", i + 1)
        end = len(self.text) if end < 0 else end
        self.inner.append(self.text[i + 1:end])
        self.add("$(" + self.text[i + 1:end] + ")")
        return end + 1

    def double_quotes(self, i):
        text, n = self.text, len(self.text)
        self.has_word = True
        while i < n and text[i] != '"':
            if text[i] == self.escape and i + 1 < n:
                if self.ps or text[i + 1] in '"\\$`\n':
                    self.add(text[i + 1].replace("\n", ""))
                else:
                    self.add(text[i:i + 2])
                i += 2
            elif text.startswith("$(", i):
                i = self.substitution(i)
            elif text[i] == "`" and not self.ps:
                i = self.backticks(i)
            else:
                self.add(text[i])
                i += 1
        return i + 1

    def run(self):
        text, n, i = self.text, len(self.text), 0
        while i < n:
            c = text[i]
            if self.ps and text[i:i + 2] in ("@'", '@"') and text[i + 2:i + 4].lstrip("\r")[:1] == "\n":
                end = text.find("\n" + c.replace("@", text[i + 1]) + "@", i)        # a here-string is text
                self.add("<here-string>")
                i = n if end < 0 else end + 3
            elif c == self.escape:
                if text[i + 1:i + 2] == "\n":
                    i += 2
                elif text[i + 1:i + 3] == "\r\n":
                    i += 3
                else:
                    self.add(text[i + 1:i + 2])
                    i += 2
            elif c == "'":
                end = text.find("'", i + 1)
                end = n if end < 0 else end
                self.add(text[i + 1:end])
                i = end + 1
            elif c == '"':
                i = self.double_quotes(i + 1)
            elif text.startswith("${", i):
                end = _closing(text, i + 2, "{", "}")
                self.add(text[i:end])
                i = end
            elif text.startswith("$(", i):
                i = self.substitution(i)
            elif c == "`":
                i = self.backticks(i)
            elif c == "#" and not self.has_word:
                end = text.find("\n", i)
                i = n if end < 0 else end
            elif self.ps and text.startswith("<#", i):
                end = text.find("#>", i)
                i = n if end < 0 else end + 2
            elif c == "\n":
                self.end_step("\n")
                i = self.read_heredocs(i + 1)
            elif c in " \t\r":
                self.end_word()
                i += 1
            elif c in "<>" and not text.startswith(("<(", ">("), i):
                if "".join(self.word).isdigit() or "".join(self.word) in ("&", "*"):
                    self.word, self.has_word = [], False
                self.end_word()
                op = re.match(r"<<<|<<|<|>>|>&|>\||>", text[i:]).group()
                self.redirect = op
                i += len(op)
                if op == ">&":                  # 2>&1 joins two streams, no file involved
                    digits = re.match(r"\d|-", text[i:])
                    if digits:
                        self.redirect = ""
                        i += 1
            elif c == "&" and text.startswith("&>", i):
                self.end_word()
                i += 1
            elif c in ";&|(){}":
                if c in "{}" and not self.ps and (self.has_word or text[i + 1:i + 2].strip(" \t\r\n;") != ""):
                    self.add(c)                 # a brace inside a word, such as {a,b} or find's {}
                    i += 1
                    continue
                op = next((o for o in ("&&", "||", ";;", "|&") if text.startswith(o, i)), c)
                self.end_step("|" if op == "|&" else op)
                self.level += (op == "(") - (op == ")")
                i += len(op)
            else:
                self.add(c)
                i += 1
        self.end_step("")
        return self


def steps(command, shell, depth=0, level=0):
    """Every step the command would run, in order, with commands nested inside others right after them."""
    if not isinstance(command, str) or depth > MAX_DEPTH:
        return []
    reader = _Reader(command, shell, level).run()
    found = []
    for step in reader.steps:
        found.append(step)
        inner = _nested(step)
        if inner:
            found.extend(steps(inner[0], inner[1], depth + 1, step.level + 1))
    for inner in reader.inner:
        found.extend(steps(inner, shell, depth + 1, level + 1))
    return found


def _nested(step):
    """(command text, shell) a step hands to another shell: bash -c "...", powershell -Command "...", cmd /c, eval."""
    args = step.args
    if step.name in SHELLS:
        for i, arg in enumerate(args[:-1]):
            if re.match(r"^-[a-z]*c$", arg):
                return args[i + 1], "bash"
        return (step.heredoc, "bash") if step.heredoc else None
    if step.name in POWERSHELLS or step.name == "cmd":
        options, shell = (("/c", "//c", "/k"), "cmd") if step.name == "cmd" else (("-c", "-command"), "powershell")
        for i, arg in enumerate(args[:-1]):
            if arg.lower() in options:
                return " ".join(args[i + 1:]), shell
    return (" ".join(args), "bash") if step.name == "eval" else None


# ------------------------------------------------------------------------------- folders

def native(path):
    """Git Bash spells the C drive /c/... Give it the spelling Windows uses."""
    m = re.match(r"^/([A-Za-z])(?=/|$)", path) if os.name == "nt" else None
    return f"{m.group(1)}:{path[2:] or '/'}" if m else path


def is_computed(word):
    """True when the word holds a variable or a command's output, so its value can't be known here."""
    return "$" in word or bool(re.search(r"%\w+%", word))


def resolve(word, here):
    """The folder a word names, starting from `here`. None when it can't be known."""
    word = re.sub(r"^(\$HOME|\$\{HOME\}|\$env:USERPROFILE|\$env:HOME|%USERPROFILE%)(?=$|[/\\])",
                  lambda _: str(Path.home()), word, flags=re.I)
    if is_computed(word) or word == "-":
        return None
    if word == "~" or word[:2] in ("~/", "~\\"):
        return os.path.normpath(os.path.join(str(Path.home()), word[2:]))
    word = native(word)
    if os.path.isabs(word):
        return os.path.normpath(word)
    return os.path.normpath(os.path.join(here, word)) if here else None


def with_folders(found, cwd):
    """(step, folder it runs in) for each step, following cd. The folder is None once it can't be known."""
    here, stack, level, outside = cwd, [], 0, {}
    for step in found:
        if step.level > level:                  # a cd inside brackets or an inner shell ends with it
            outside[level] = here
        elif step.level < level:
            here = outside.get(step.level, here)
        level = step.level
        if step.name in ("cd", "chdir", "pushd", "set-location", "sl", "push-location"):
            stack.append(here)
            targets = [a for a in step.args if a.lower() not in ("--", "-path", "-literalpath", "/d")]
            here = resolve(targets[0], here) if targets else str(Path.home())
        elif step.name in ("popd", "pop-location"):
            here = stack.pop() if stack else None
        yield step, here


# ------------------------------------------------------------------------------- git

_GIT_VALUE_OPTIONS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix", "--config-env"}


class GitStep:
    """A git command split up: which folder, which settings, which sub-command, and its own words."""

    def __init__(self, step, here):
        self.folder, self.settings, rest = here, [], list(step.args)
        while rest and rest[0].startswith("-"):
            option = rest.pop(0)
            if option in _GIT_VALUE_OPTIONS and rest:
                value = rest.pop(0)
                if option == "-C":
                    self.folder = resolve(value, self.folder)
                elif option == "-c":
                    self.settings.append(value)
        self.sub = rest[0] if rest else ""
        self.args = rest[1:]


def short_flags(args):
    """The letters of every bundled short option: ["-fu", "x"] gives {"f", "u"}. Stops at --."""
    letters = set()
    for arg in args:
        if arg == "--":
            break
        if re.match(r"^-[A-Za-z]+$", arg):
            letters.update(arg[1:])
    return letters
