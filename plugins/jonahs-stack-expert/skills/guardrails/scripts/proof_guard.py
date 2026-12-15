"""proof-guard: when a reply says something was saved, committed, pushed or tested, checks the chat for proof.

It runs when Claude finishes a reply. It looks for a plain claim ("pushed to main", "all tests pass"), then looks
through the chat's own transcript, and its helpers', for a command that worked and would make the claim true. With no
proof it sends the reply back once. It never sends the same turn back twice, so it can't loop.

Questions, plans, "not yet", "if the tests pass" and quoted text aren't claims, and it leaves those alone.
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from command_reader import GitStep, command_name, steps  # noqa: E402
from guard_common import clear_old_notes, notes_folder, run, short_hash, text_field  # noqa: E402

GUARD = "proof-guard"
MAX_BYTES = 80_000_000          # a longer chat than this would take too long to read, so the reply goes through

# ------------------------------------------------------------------------------- what counts as a claim

_PLACE = r"(?:git\s?hub|gitlab|bitbucket|origin|main|master|remote|upstream|CODE|(?:the|your|our) (?:remote|repo\w*|branch))"
_WORK = r"(?:changes?|commits?|branch|fix(?:es)?|code|work|updates?|files?|edits?|repo|tag|version)"
CLAIMS = {
    "pushed": re.compile(
        rf"(?<!the )(?<!a )\bpushed\b(?=\s*$|\s+(?:it |them |this |that |everything |both |all )?(?:up )?to {_PLACE}\b"
        rf"|\s+(?:it|them|everything|both|all of it)\s*$|\s+(?:\S+ ){{0,4}}{_WORK}\b|\s+(?:now|successfully|as well|too)\b)", re.I),
    "committed": re.compile(
        rf"(?<!the )(?<!a )\bcommitted\b(?!\s+to\b(?! {_PLACE}\b))(?!\s+(?:nothing|crime))", re.I),
    "saved": re.compile(
        r"(?<!the )(?<!a )(?<!your )\bsaved\b(?!\s+(?:you|us|me|him|her|time|money|hours?|minutes?|about|roughly|around|some|nothing|"
        r"a (?:lot|few|bit|ton|couple)|\d+)\b)", re.I),
    "tests pass": re.compile(
        r"\b(?:tests?|test suite|suite|specs?)\b[^,]{0,25}?\b(?:pass(?:es|ed|ing)?|green|succeed(?:s|ed)?)\b"
        r"(?!\s+(?:a|an|the|its|their|it|them|in a|through|into|over|along|down|data|values?|arguments?)\b)"
        r"|\b\d+(?:\s*(?:/|of|out of)\s*\d+)?\s+(?:tests?\s+)?(?:passed|passing)\b", re.I),
    "tested": re.compile(r"(?<!the )(?<!a )(?<![-\w])tested\b(?!\s+(?:positive|negative|nothing))", re.I),
}

# Before the claim, anywhere in the sentence: it's about what might happen, or about somebody else's word.
_MAYBE = re.compile(r"\b(?:if|once|unless|until|assuming|as soon as|whenever|in case|whether|so that|would|should)\b", re.I)
# Before the claim, in the same part of the sentence: it's denied, planned, asked for or reported.
_NOT_A_CLAIM = re.compile(
    r"n't\b|\b(?:not|never|no|nothing|none|nobody|neither|nor|without|unable|cannot|yet to|will|could|can|may|might|must|"
    r"going to|needs?|want|wants|let me|to be|to get|to have|gets?|make sure|ensure|check|verify|confirm|see|when|after|"
    r"before|while|says?|said|reports?|reported|claims?|claimed|according|shows?|think|believe|assume|hopefully|"
    r"zero|0|yesterday|you(?:'ve| have| already| just)*\s*$)\b|\byou(?:'ve| have| already| just)*\s*$", re.I)
_EARLIER = re.compile(r"\b(?:already|earlier|previous(?:ly)?|yesterday|ago|last (?:chat|session|time|week|month|night))\b", re.I)
_FAILURES = re.compile(r"\b(?:fail(?:s|ed|ing|ures?)?|errors?|broken|except|skipped)\b", re.I)
_NO_FAILURES = re.compile(r"\b(?:0|no|zero|without(?: any)?|none) (?:\w+ )?(?:fail\w*|errors?|skipped)\b", re.I)
_PARTS = re.compile(r",\s+|\s+(?:and|but|so|then|plus|because|which)\s+|\s+[-–—]+\s+|[:()]\s*|\s+\(")


def sentences(reply):
    """The reply's own sentences, without code blocks, quoted lines or quoted words."""
    text = re.sub(r"```.*?(?:```|\Z)|~~~.*?(?:~~~|\Z)", " ", reply.replace("’", "'"), flags=re.S)
    text = re.sub(r"`[^`\n]*`", "CODE", text)
    text = re.sub(r'"[^"\n]{0,300}"|“[^”\n]{0,300}”', "QUOTE", text)
    for line in text.splitlines():
        if line.lstrip().startswith(">"):
            continue
        line = re.sub(r"[*_#|]+", " ", line)
        for sentence in re.split(r"(?<=[.!?;])\s+", line):
            if sentence.strip() and not sentence.rstrip().endswith("?"):
                yield sentence.strip().rstrip(".!;")


def claims_in(reply):
    """The kinds of claim a reply makes, in the order CLAIMS lists them."""
    found = set()
    for sentence in sentences(reply):
        sentence = re.sub(r"\bI can confirm(?: that)?\b", "", sentence, flags=re.I)
        if _EARLIER.search(sentence):
            continue
        failures = bool(_FAILURES.search(_NO_FAILURES.sub("", sentence)))
        before, denied = "", False
        for part in _PARTS.split(sentence):
            starts_bare = re.match(r"\s*(?:or |and |also |even |fully )?(?:saved|committed|pushed|tested)\b", part, re.I)
            denied = denied and bool(starts_bare)       # "I haven't saved, committed or pushed it": the "n't" carries on
            for kind, pattern in CLAIMS.items():
                for m in pattern.finditer(part):
                    if denied or _MAYBE.search(before + part[:m.start()]) or _NOT_A_CLAIM.search(part[:m.start()]):
                        denied = True
                        continue
                    share = re.search(r"(\d+)\s*(?:/|of|out of)\s*(\d+)", m.group())
                    if kind == "tests pass" and (failures or share and share.group(1) != share.group(2)):
                        continue
                    found.add(kind)
            denied = denied or bool(re.search(r"n't\b|\b(?:not|never|nothing|neither)\b", part, re.I))
            before += part + " "
    return [k for k in CLAIMS if k in found]


# ------------------------------------------------------------------------------- what the chat shows was done

LOOKING_TOOLS = {"Read", "Grep", "Glob", "LS", "WebSearch", "TodoWrite", "ToolSearch", "Skill", "AskUserQuestion", "Agent",
                 "Task", "BashOutput", "TaskOutput", "TaskCreate", "TaskUpdate", "TaskGet", "TaskList", "TaskStop",
                 "EnterPlanMode", "ExitPlanMode", "SendMessage", "Monitor", "ListMcpResourcesTool", "ReadMcpResourceTool"}
WRITING_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
LOOKING_COMMANDS = {"ls", "dir", "cat", "grep", "egrep", "rg", "ag", "find", "fd", "head", "tail", "less", "more", "echo", "printf",
                    "pwd", "cd", "wc", "which", "where", "type", "file", "stat", "du", "df", "ps", "pgrep", "date", "whoami", "env",
                    "sleep", "true", "test", "[", "[[", "diff", "sort", "uniq", "cut", "awk", "jq", "tree", "git", "code", "export",
                    "get-childitem", "gci", "get-content", "gc", "select-string", "sls", "get-process", "get-item", "test-path",
                    "get-location", "write-output", "write-host", "select-object", "where-object", "measure-object", "set-location"}
TEST_RUNNERS = {"pytest", "py.test", "jest", "vitest", "mocha", "ava", "tap", "rspec", "phpunit", "ctest", "tox", "nox", "playwright",
                "cypress", "karma", "bats", "gotestsum", "nextest", "unittest", "doctest", "nose2", "pester", "invoke-pester"}
NOT_RUNNERS = LOOKING_COMMANDS | {"mkdir", "rm", "cp", "mv", "touch", "sed", "ln", "chmod", "tar", "zip", "unzip", "curl", "wget", "pip",
                                  "pip3", "remove-item", "copy-item", "move-item", "new-item", "set-content", "gh", "open", "start"}
CODE_FILES = re.compile(r"\.(?:py|[cm]?[jt]sx?|vue|svelte|astro|go|rs|rb|php|java|kt|cs|c|cc|cpp|h|hpp|swift|scala|ex|exs|sh|ps1|sql|"
                        r"lua|dart)$", re.I)

PUSH_OR_COMMIT_FAILED = re.compile(r"^\s*(?:fatal|error):|\[(?:remote )?rejected\]|failed to push|^Aborting", re.M)
TESTS_FAILED = re.compile(r"\b[1-9]\d* (?:tests? )?(?:failed|failing|failures?|errors?)\b|\b(?:failures|errors)=[1-9]|^FAILED\b|"
                          r"^--- FAIL|test result: FAILED|^Tests:.*\b[1-9]\d* failed", re.M | re.I)
PUSH_WORKED = re.compile(r"^\s*(?:[0-9a-f]+\.\.\.?[0-9a-f]+|\* \[new (?:branch|tag)\])\s+\S+\s+-> ", re.M)
COMMIT_WORKED = re.compile(r"^\[[^\]\n]+ [0-9a-f]{7,}\]", re.M)


def is_test(step):
    if step.name in NOT_RUNNERS or not step.words:
        return False
    if any(command_name(w) in TEST_RUNNERS for w in step.words[:5]):
        return True
    return any(re.search(r"(?:^|[^a-z])(?:tests?|specs?)(?:[^a-z]|$)", w, re.I) for w in step.words[:5] if "\n" not in w)


class Evidence:
    """What worked, and when. `at` numbers grow with time; 0 means it never happened."""

    def __init__(self):
        self.at = 0
        self.commit = self.push = self.saved = self.used = self.code_edit = 0
        self.test, self.test_ok = 0, False

    def shell(self, command, shell, ok, output):
        for step in steps(command, shell):
            self.at += 1
            git = GitStep(step, None) if step.name == "git" else None
            if git and git.sub == "commit" and "--dry-run" not in git.args:
                if (ok or COMMIT_WORKED.search(output)) and not PUSH_OR_COMMIT_FAILED.search(output):
                    self.commit = self.saved = self.at
                elif COMMIT_WORKED.search(output):      # the commit worked, and something after it didn't
                    self.commit = self.saved = self.at
            elif git and git.sub == "push" and "--dry-run" not in git.args or step.name == "gh" and step.args[:2] == ["pr", "create"]:
                if (ok or PUSH_WORKED.search(output)) and not PUSH_OR_COMMIT_FAILED.search(output):
                    self.push = self.at
            elif is_test(step):
                self.test, self.test_ok = self.at, ok and not TESTS_FAILED.search(output)
                self.used = self.at if ok else self.used
            elif ok and (step.writes_file or git and git.sub not in ("status", "log", "diff", "show", "branch", "fetch", "remote")):
                self.saved = self.at
            elif ok and step.name and step.name not in LOOKING_COMMANDS:
                self.saved = self.used = self.at

    def tool(self, name, asked, ok, output):
        self.at += 1
        if name in ("Bash", "PowerShell"):
            self.shell(text_field(asked, "command"), "powershell" if name == "PowerShell" else "bash", ok, output)
        elif not ok:
            return
        elif name in WRITING_TOOLS:
            self.saved = self.at
            if CODE_FILES.search(text_field(asked, "file_path")):
                self.code_edit = self.at
        elif name not in LOOKING_TOOLS:             # connectors, browsers and anything else that does things
            self.saved = self.used = self.at
            if "push" in name or "create_or_update_file" in name:
                self.push = self.commit = self.at

    def missing(self, kind):
        """Plain words for the proof that isn't there, or None when the claim holds up."""
        if kind == "saved" and not self.saved:
            return "saved", "nothing in this chat wrote a file"
        if kind == "committed" and not self.commit:
            return "committed", "no `git commit` in this chat worked"
        if kind == "pushed" and not self.push:
            return "pushed", "no `git push` in this chat worked"
        if kind == "pushed" and self.push < self.commit:
            return "pushed", "the last `git push` that worked came before the last commit"
        if kind == "tests pass":
            if not self.test:
                return "passing its tests", "no test command ran in this chat"
            if not self.test_ok:
                return "passing its tests", "the last test run failed, or hasn't finished"
            if self.code_edit > self.test:
                return "passing its tests", "the code was edited after the last test run"
        if kind == "tested" and not (self.used or self.test):
            return "tested", "nothing in this chat ran or opened it"
        return None


def read_rows(files):
    """Every transcript line from the chat and its helpers, oldest first."""
    rows = []
    for file in files:
        stamp = ""
        with open(file, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if not any(mark in line for mark in ('"tool_use"', '"tool_result"', "<bash-", "<task-notification>")):
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if isinstance(row, dict):
                    stamp = row.get("timestamp") if isinstance(row.get("timestamp"), str) else stamp
                    rows.append((stamp, line, row))
    rows.sort(key=lambda r: r[0])                   # steady sort, so rows with the same time keep their order
    return rows


def flat_text(content):
    if isinstance(content, str):
        return content
    blocks = content if isinstance(content, list) else []
    return "\n".join(b["text"] for b in blocks if isinstance(b, dict) and isinstance(b.get("text"), str))


def gather(files):
    seen, asked, waiting, typed = Evidence(), {}, {}, None
    for _, line, row in read_rows(files):
        if "<task-notification>" in line:           # a background command has finished
            for use, status in re.findall(r"<tool-use-id>([^<]+)</tool-use-id>.*?<status>(\w+)</status>", line):
                if use in waiting:
                    name, what = waiting.pop(use)
                    seen.tool(name, what, status == "completed", "")
        message = row.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                asked[block.get("id")] = (str(block.get("name")), block.get("input"))
            elif block.get("type") == "tool_result" and block.get("tool_use_id") in asked:
                name, what = asked.pop(block["tool_use_id"])
                output = flat_text(block.get("content"))
                if "running in background with ID" in output[:300]:
                    waiting[block["tool_use_id"]] = (name, what)
                    if any(is_test(s) for s in steps(text_field(what, "command"), "bash")):
                        seen.at += 1
                        seen.test, seen.test_ok = seen.at, False
                else:
                    seen.tool(name, what, not block.get("is_error"), output)
        if row.get("type") == "user" and "<bash-" in line:      # a command the person ran themselves with !
            text = flat_text(content)
            said = re.search(r"<bash-input>(.*?)</bash-input>", text, re.S)
            typed = said.group(1) if said else typed
            if typed and "<bash-stdout>" in text:
                seen.shell(typed, "bash", True, text)
                typed = None
    return seen


# ------------------------------------------------------------------------------- putting it together

def problems(kinds, transcript):
    helpers = transcript.with_suffix("") / "subagents"
    files = [transcript] + (sorted(helpers.rglob("*.jsonl")) if helpers.is_dir() else [])
    if sum(f.stat().st_size for f in files) > MAX_BYTES:
        return []
    seen = gather(files)
    return [gap for gap in map(seen.missing, kinds) if gap]


def decide(payload):
    reply, path = text_field(payload, "last_assistant_message"), text_field(payload, "transcript_path")
    if payload.get("hook_event_name") != "Stop" or payload.get("stop_hook_active") or not reply or not path:
        return None
    kinds = claims_in(reply)
    transcript = Path(path)
    if not kinds or not transcript.is_file():
        return None
    folder = notes_folder(GUARD, payload)
    mark = folder / short_hash(payload.get("prompt_id") or reply)
    if mark.exists():
        return None
    first_line = transcript.open(encoding="utf-8", errors="replace").readline()
    if not first_line.lstrip().startswith("{"):
        return None                                 # not a transcript this guard knows how to read
    gaps = problems(kinds, transcript)
    if gaps:
        time.sleep(0.4)                             # the transcript is written a moment behind the chat
        gaps = problems(kinds, transcript)
    if not gaps:
        return None
    if not folder.exists():
        clear_old_notes(GUARD)
        folder.mkdir(parents=True, exist_ok=True)
    mark.touch()
    listed = "; ".join(f"it says something is {claim}, but {why}" for claim, why in gaps)
    return {"decision": "block", "reason": (
        f"proof-guard: {listed}. Do it now and read the result, or reword the reply so it says what's really done. If it was "
        "done somewhere this check can't see, such as another chat, another terminal or inside a script, say that in the "
        "reply and finish. This check won't ask again for this message.")}


if __name__ == "__main__":
    run(GUARD, decide)
