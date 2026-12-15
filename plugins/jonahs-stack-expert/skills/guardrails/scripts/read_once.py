"""read-once: refuses to reread lines that are already in this chat, when the file hasn't changed since.

It runs at three moments:
  after a Read works      notes which lines were shown, plus the file's size and time of last change
  before a Read           refuses once when every line asked for has been shown and the file is the same
  after compact or clear  forgets everything, because the chat no longer holds those lines

Asking again straight after a refusal goes through. Claude Code can drop old results from a long chat without telling
any hook, so Claude has to be able to say "I really don't have it any more".
"""
import json
import os
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard_common import chat_folder, clear_old_notes, deny, notes_folder, run, short_hash, text_field  # noqa: E402

GUARD = "read-once"


def whole(value, default=None):
    """value when it's a whole number above zero, else default. (True and "7" don't count.)"""
    return value if type(value) is int and value > 0 else default


def notes_file(payload, path):
    return notes_folder(GUARD, payload) / (short_hash(os.path.normcase(os.path.abspath(path))) + ".jsonl")


def read_notes(file, stamp):
    """(ranges shown, total lines, refused last time) for this exact version of the file."""
    shown, total, refused = [], 0, None
    try:
        lines = file.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return shown, total, refused
    for line in lines:
        try:
            note = json.loads(line)
        except ValueError:
            continue                                # two reads at once can tangle a line
        if note.get("stamp") != stamp:
            continue
        if "refused" in note:
            refused = note["refused"]
        else:
            shown.append((note["first"], note["last"]))
            total, refused = note["total"], None
    return shown, total, refused


def add_note(file, **note):
    if not file.parent.exists():
        clear_old_notes(GUARD)
        file.parent.mkdir(parents=True, exist_ok=True)
    with open(file, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(note) + "\n")


def covered(first, last, shown):
    """True when every line from first to last sits inside the ranges already shown."""
    for a, b in sorted(shown):
        if a > first:
            return False
        first = max(first, b + 1)
        if first > last:
            return True
    return False


def stamp_of(path):
    info = os.stat(path)
    return [info.st_size, info.st_mtime_ns]


def before_read(payload, path):
    want = payload["tool_input"]
    if not os.path.isfile(path):
        return None
    file, stamp = notes_file(payload, path), stamp_of(path)
    shown, total, refused = read_notes(file, stamp)
    if not shown:
        return None
    first = whole(want.get("offset"), 1)
    last = min(total, first + whole(want.get("limit"), total) - 1)
    asked = [first, last]
    if first > last or refused == asked or not covered(first, last, shown):
        return None
    add_note(file, stamp=stamp, refused=asked)
    return deny(f"read-once: lines {first} to {last} of {os.path.basename(path)} are already in this chat, and the file hasn't "
                "changed since. Use what's above. To look at a different part, ask for those lines. If the text really is "
                "gone from the chat, ask for the same lines again and it'll go through.")


def after_read(payload, path):
    response = payload.get("tool_response")
    shown = response.get("file") if isinstance(response, dict) and response.get("type") == "text" else None
    if not isinstance(shown, dict) or not isinstance(shown.get("content"), str):
        return                                      # a picture, a PDF, or a shape this guard doesn't know
    first, count, total = (whole(shown.get(k)) for k in ("startLine", "numLines", "totalLines"))
    if not (first and count and total):
        return
    count = min(count, shown["content"].count("\n") + 1)
    add_note(notes_file(payload, path), stamp=stamp_of(path), first=first, last=first + count - 1, total=total)


def decide(payload):
    event = payload.get("hook_event_name")
    if event == "SessionStart":
        if payload.get("source") in ("compact", "clear"):
            shutil.rmtree(chat_folder(GUARD, payload), ignore_errors=True)
        return None
    path = text_field(payload, "tool_input", "file_path")
    if not path or payload.get("tool_name") != "Read" or payload["tool_input"].get("pages"):
        return None
    if event == "PreToolUse":
        return before_read(payload, path)
    if event == "PostToolUse":
        after_read(payload, path)
    return None


if __name__ == "__main__":
    run(GUARD, decide)
