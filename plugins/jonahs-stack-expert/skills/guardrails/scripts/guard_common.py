"""What every guard shares: reading the hook's input, answering, keeping small notes, and failing safely.

THE ONE RULE: a guard that breaks must let work continue. Every guard runs inside run() below, which catches any
error, writes one line to errors.log and says nothing to Claude Code, so the action goes ahead.

Works on Python 3.8 and newer with the standard library only. No network, ever.
"""
import datetime
import hashlib
import json
import os
import shutil
import sys
import time
import traceback
from pathlib import Path

KEEP_DAYS = 7
MAX_LOG_BYTES = 200_000


def config_dir():
    """Claude Code's own folder: ~/.claude, or wherever CLAUDE_CONFIG_DIR points."""
    custom = os.environ.get("CLAUDE_CONFIG_DIR")
    return Path(custom) if custom else Path.home() / ".claude"


def home_dir():
    """The guards' folder: bin (their scripts), state (their notes) and errors.log."""
    return config_dir() / "guardrails"


def short_hash(text):
    return hashlib.sha256(str(text).encode("utf-8", "replace")).hexdigest()[:16]


def chat_folder(guard, payload):
    """Where one guard keeps its notes about one chat. The names are hashed, so no content lands on disk."""
    return home_dir() / "state" / guard / short_hash(payload.get("session_id"))


def notes_folder(guard, payload):
    """The same, one level down: the main chat and each helper get a folder of their own."""
    return chat_folder(guard, payload) / short_hash(payload.get("agent_id") or "main")


def clear_old_notes(guard):
    """Drop this guard's notes for chats nobody has touched in a week."""
    root = home_dir() / "state" / guard
    limit = time.time() - KEEP_DAYS * 86400
    for folder in root.iterdir() if root.is_dir() else ():
        if folder.stat().st_mtime < limit:
            shutil.rmtree(folder, ignore_errors=True)


def text_field(payload, *path):
    """payload[a][b]... when it's a string, else an empty string."""
    for key in path:
        payload = payload.get(key) if isinstance(payload, dict) else None
    return payload if isinstance(payload, str) else ""


def deny(reason):
    """The answer that stops a tool call. Claude reads the reason."""
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                   "permissionDecisionReason": reason}}


def note_error(guard, exc):
    """One line: when, which guard, what kind of error, where. Never the message, which could quote your files."""
    try:
        last = traceback.extract_tb(exc.__traceback__)[-1:]
        where = f"{os.path.basename(last[0].filename)}:{last[0].lineno}" if last else "?"
        log = home_dir() / "errors.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        if log.exists() and log.stat().st_size > MAX_LOG_BYTES:
            return
        with open(log, "a", encoding="utf-8") as fh:
            fh.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {guard} {type(exc).__name__} {where}\n")
    except Exception:
        pass


def run(guard, decide):
    """Read the hook's JSON, ask decide(payload) for an answer, print it. Always exits 0."""
    try:
        payload = json.loads(sys.stdin.buffer.read().decode("utf-8-sig", "replace").strip() or "null")
    except ValueError:
        payload = None                      # not from Claude Code, so there's nothing to judge
    try:
        answer = decide(payload) if isinstance(payload, dict) else None
        if answer:
            print(json.dumps(answer), flush=True)
    except Exception as exc:
        note_error(guard, exc)
    sys.exit(0)
