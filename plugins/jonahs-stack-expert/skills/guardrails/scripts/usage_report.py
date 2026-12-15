"""Adds up how many tokens your Claude Code chats used, by project, and the main chat against its helpers.

  python usage_report.py                 the last 30 days
  python usage_report.py --days 7        the last week   (--days 0 for everything there is)
  python usage_report.py --json          the same numbers as JSON

It reads the transcript files Claude Code keeps on this computer and prints counts only: never a message, a file name
from inside a chat, or anything you typed. Claude Code deletes transcripts after 30 days unless cleanupPeriodDays says
otherwise, so older chats can't be counted.

Each reply is stored as several lines that repeat the same usage, so it counts each reply once, by its id. That also
keeps a branched or resumed chat from being counted twice.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard_common import config_dir  # noqa: E402

FIELDS = {"input": "input_tokens", "cache_write": "cache_creation_input_tokens", "cache_read": "cache_read_input_tokens",
          "output": "output_tokens"}


def blank():
    return {"messages": 0, **{k: 0 for k in FIELDS}, "total": 0}


def when(stamp):
    try:
        return datetime.datetime.fromisoformat(str(stamp).replace("Z", "+00:00"))
    except ValueError:
        return None


def collect(folder, days):
    """{reply id: (project, "main" or "helpers", usage)}, the chats seen, and how many lines couldn't be read."""
    since = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days) if days else None
    replies, chats, unreadable = {}, {"main": set(), "helpers": set()}, 0
    for project in sorted(p for p in folder.iterdir() if p.is_dir()):
        for file in sorted(project.rglob("*.jsonl")):
            helper = "subagents" in file.relative_to(project).parts
            with open(file, encoding="utf-8", errors="replace") as fh:
                for number, line in enumerate(fh):
                    try:
                        row = json.loads(line)
                    except ValueError:
                        unreadable += line.strip() != ""
                        continue
                    message = row.get("message") if isinstance(row, dict) else None
                    usage = message.get("usage") if isinstance(message, dict) else None
                    if not isinstance(usage, dict):
                        continue
                    stamp = when(row.get("timestamp"))
                    if since and (stamp is None or stamp.tzinfo is None or stamp < since):
                        continue
                    role = "helpers" if helper or row.get("isSidechain") else "main"
                    key = message.get("id") or row.get("requestId") or f"{file}:{number}"
                    counts = {k: usage.get(v) if isinstance(usage.get(v), int) else 0 for k, v in FIELDS.items()}
                    if key in replies:              # the same reply again: keep the biggest number seen for each count
                        old = replies[key][2]
                        replies[key] = replies[key][:2] + ({k: max(old[k], counts[k]) for k in FIELDS},)
                    else:
                        replies[key] = (project.name, role, counts)
                        chats[role].add(file)
    return replies, chats, unreadable


def add_up(replies, chats, unreadable, days):
    report = {"days": days, "total": {"chats": len(chats["main"]), "helpers": len(chats["helpers"]), **blank()},
              "projects": {}, "unreadable_lines": unreadable}
    for project, role, counts in replies.values():
        side = report["projects"].setdefault(project, {"main": blank(), "helpers": blank()})[role]
        for row in (side, report["total"]):
            row["messages"] += 1
            for k in FIELDS:
                row[k] += counts[k]
            row["total"] += sum(counts.values())
    return report


def show(report, folder):
    def line(label, row):
        cells = [row["messages"]] + [row[k] for k in FIELDS] + [row["total"]]
        return f"{label[:42]:<42}" + "".join(f"{c:>14,}" for c in cells)
    period = f"the last {report['days']} days" if report["days"] else "all the chats still on this computer"
    print(f"Token use in {period}, from {folder}\n")
    print(f"{'':<42}" + "".join(f"{h:>14}" for h in ("replies", "input", "cache write", "cache read", "output", "total")))
    ranked = sorted(report["projects"].items(), key=lambda p: -(p[1]["main"]["total"] + p[1]["helpers"]["total"]))
    for name, sides in ranked:
        print(line(name, sides["main"]))
        if sides["helpers"]["messages"]:
            print(line("  helpers", sides["helpers"]))
    total = report["total"]
    print(line("All projects", total))
    helpers = sum(p["helpers"]["total"] for p in report["projects"].values())
    if total["total"]:
        print(f"\n{total['chats']} chats and {total['helpers']} helper runs. Helpers used {helpers / total['total']:.0%} of "
              f"the tokens, and cache reads were {total['cache_read'] / total['total']:.0%}.")
    if report["unreadable_lines"]:
        print(f"{report['unreadable_lines']} line(s) couldn't be read and were skipped.")
    print("Claude Code deletes transcripts after 30 days unless cleanupPeriodDays says otherwise.")


def main():
    parser = argparse.ArgumentParser(description="Token use from your local Claude Code transcripts. Counts only.")
    parser.add_argument("--days", type=int, default=30, help="how far back to look; 0 for everything (default 30)")
    parser.add_argument("--projects-dir", type=Path, default=None, help="where the transcripts are")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()
    folder = args.projects_dir or config_dir() / "projects"
    replies, chats, unreadable = collect(folder, args.days) if folder.is_dir() else ({}, {"main": (), "helpers": ()}, 0)
    if not replies and not args.json:
        print(f"No chats found in {folder} for that period.")
        return 0
    report = add_up(replies, chats, unreadable, args.days)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(errors="replace")
        show(report, folder)
    return 0


if __name__ == "__main__":
    sys.exit(main())
