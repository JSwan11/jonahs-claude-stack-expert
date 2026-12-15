"""loop-breaker: when the same tool call has failed three times, says so, so Claude changes approach.

It only adds a note beside the error. It never blocks anything. The count starts again when the call works, when you
send a new message, and for each helper. It speaks at the third failure and every third one after that.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard_common import clear_old_notes, notes_folder, run, short_hash  # noqa: E402

GUARD = "loop-breaker"
LIMIT = 3
NOT_THE_POINT = ("description", "timeout", "run_in_background")     # changing these doesn't make it a new attempt


def count_file(payload):
    """One small file per call that's been failing. The call is hashed, so none of it lands on disk."""
    asked = payload.get("tool_input")
    if isinstance(asked, dict):
        asked = {k: " ".join(v.split()) if isinstance(v, str) else v for k, v in asked.items() if k not in NOT_THE_POINT}
    call = json.dumps([payload.get("prompt_id"), payload.get("tool_name"), asked], sort_keys=True)
    return notes_folder(GUARD, payload) / short_hash(call)


def decide(payload):
    if not payload.get("tool_name"):
        return None
    file = count_file(payload)
    if payload.get("hook_event_name") == "PostToolUse":
        if file.exists():
            file.unlink()
        return None
    if payload.get("hook_event_name") != "PostToolUseFailure" or payload.get("is_interrupt"):
        return None
    if not file.parent.exists():
        clear_old_notes(GUARD)
        file.parent.mkdir(parents=True, exist_ok=True)
    with open(file, "a", encoding="utf-8") as fh:
        fh.write(".")
    failures = file.stat().st_size
    if failures % LIMIT:
        return None
    return {"hookSpecificOutput": {"hookEventName": "PostToolUseFailure", "additionalContext": (
        f"loop-breaker: this exact {payload['tool_name']} call has now failed {failures} times since the person's last "
        "message, so running it again unchanged is unlikely to help. What usually does: read the whole error, check the one "
        "assumption it points at, then try something different. If nothing different is left to try, the person would rather "
        "hear what was tried and what the error says.")}}


if __name__ == "__main__":
    run(GUARD, decide)
