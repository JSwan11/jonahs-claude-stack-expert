# Scheduled jobs

A setup that's healthy today drifts by next month. A skill gets renamed, a hook points at a file that moved, a
new Claude feature makes one of your workarounds pointless. These jobs run in the background and tell you, so you
find out from a short note and not from a job that failed.

All six are **look-only**. They read, they report, and they don't change anything. Section 3 explains why.

The examples use Harbour & Pine, a made-up furniture repair shop run by Dana.

## 1. The six jobs

| Job | How often | What it checks | Why it's worth having |
|---|---|---|---|
| Daily health check | Every day | The guardrails `health_check.py`: broken skill or agent headers, hooks pointing at missing files, settings that aren't valid JSON, a `CLAUDE.md` that has grown too long | These fail quietly. A skill with a broken header just doesn't load, and you'd never see an error |
| New-feature scan | Every two weeks | Asks Claude to read the official docs and release notes, and list what's new that could replace a workaround or save you money | The tool changes quickly, and nobody reads release notes weekly |
| Weekly tidy report | Weekly | Lists stale files, leftover test folders, old `.bak` copies and a `CLAUDE.md` that has crept up. Names them and moves nothing | Clutter slows every chat down, and a list is enough for you to act on |
| Morning brief | Weekday mornings | Reads the other jobs' results and the top of each `PROGRESS.md`. Gives you five lines | One place to look, so you don't open six files |
| Spend-spike alert | Daily | Runs `usage_report.py --compare` and flags a week that used far more than your usual one | A runaway helper loop is much cheaper to catch on day two than at the end of the month |
| "Waiting on you" list | Daily | Collects every "Waiting on you" line from your `PROGRESS.md` files | Decisions only you can make are the easiest thing to forget |

You don't need all six. If you only set up one, make it the daily health check.

## 2. The rules every job follows

1. **Look-only by default.** It reports. It doesn't fix.
2. **It logs to a file.** Every run appends a dated entry, so you can answer "did it run last Tuesday?" without
   guessing.
3. **It has a `--dry-run`.** One flag that prints what it would do and does nothing, so you can test a new job
   without a side effect.
4. **A failed job has to show up somewhere you'll see it.** This is the rule people skip. A job that crashes
   silently looks exactly like a job that found nothing. Every failure, and every "found something," adds a line to
   one file (`NEEDS-ATTENTION.md` below) that the morning brief reads.
5. **A job that couldn't look says so.** "Couldn't run" and "ran and found nothing" are different results. See
   [house rule 6](HOUSE-RULES.md).
6. **It has a budget.** Any job that calls Claude gets a spend cap and a short list of allowed tools.

## 3. Why look-only is the default

An unattended job has nobody to say "wait, not that one." A tidy job that deletes the wrong folder at 3 a.m. is a
bad morning. A job that writes "these six files look stale" costs you thirty seconds and loses nothing.

When a report keeps listing the same safe fix, that's your signal to do it by hand the first few times. Only
after you trust it should you think about letting a job change something, and it should be one narrow thing, with
a backup, and a way to undo it.

## 4. A worked example: the daily health check

The guardrails skill already ships `health_check.py`. It reads your setup and changes nothing. It exits with `0`
when all is well and `1` when something needs fixing, and it prints file paths and names, never what's in your
files. That makes it a good scheduled job. All that's missing is a small wrapper that follows the rules above.

Save this as `daily_health.py` somewhere permanent, such as a `jobs` folder inside your Claude folder:

```python
"""Runs the guardrails health check once a day and records the result where you'll see it. Look-only.

  python daily_health.py --check PATH --dry-run   show what it would do, change nothing
  python daily_health.py --check PATH             run it for real

PATH is the full path to health_check.py, in the guardrails skill's scripts folder.
"""
import argparse
import datetime
import subprocess
import sys
from pathlib import Path

HOME = Path.home() / ".claude"
LOG = HOME / "jobs" / "daily-health.log"
STATUS = HOME / "jobs" / "NEEDS-ATTENTION.md"            # one line per job that failed or found something


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="show what would run and write nothing")
    ap.add_argument("--check", required=True, help="the full path to health_check.py")
    args = ap.parse_args()
    command = [sys.executable, "-I", args.check]
    if args.dry_run:
        print("Would run:", " ".join(command))
        print("Would append to:", LOG)
        print("Would write to:", STATUS, "if anything needs attention")
        return 0
    LOG.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    try:
        done = subprocess.run(command, capture_output=True, text=True, timeout=300)
        output, code = done.stdout + done.stderr, done.returncode
    except (OSError, subprocess.TimeoutExpired) as problem:
        output, code = f"Could not run the check: {problem}", 2
    with open(LOG, "a", encoding="utf-8") as log:
        log.write(f"=== {now} (exit {code})\n{output}\n")
    if code != 0:      # 1 means it found something to fix. Anything else means the check itself failed.
        what = "found something to fix" if code == 1 else "did not run properly"
        with open(STATUS, "a", encoding="utf-8") as note:
            note.write(f"- {now} daily health check {what}. Details: {LOG}\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
```

Try it before you schedule it. The path is wherever the plugin's guardrails skill lives on your computer. Ask Claude
to find it if you're not sure.

```txt
python daily_health.py --check "<path to health_check.py>" --dry-run
```

You should see three "Would..." lines and nothing written. Then run it once for real, and open
`daily-health.log` in the `jobs` folder inside your Claude folder. You should see a dated entry with the check's output.

How it follows the rules:

| Rule | Where it shows up |
|---|---|
| Look-only | It only runs the checker, which reads and reports |
| Logs to a file | Every run appends to `daily-health.log` |
| `--dry-run` | Prints what it would do and writes nothing |
| Failure shows up | Exit code 1 (found something) or any other failure adds a line to `NEEDS-ATTENTION.md` |
| Couldn't look | A crash or a timeout is recorded as "did not run properly," which is a different line from "found something to fix" |

The same shape works for the other five jobs. Swap in a different command and keep the rest.

## 5. The jobs that call Claude

Three of the jobs need Claude to read and summarise. Run those with `claude -p` ("print mode"), which runs one
prompt without a chat window and exits. Flags used below, all from the
[Claude Code CLI reference](https://code.claude.com/docs/en/cli-reference) and the
[headless page](https://code.claude.com/docs/en/headless):

| Flag | What it does |
|---|---|
| `-p "prompt"` | Run once and print the answer |
| `--permission-mode dontAsk` | Anything that would normally ask is refused. Nobody's there to click yes |
| `--allowedTools "Read" "Glob" "Grep"` | The tools allowed to run without asking. Keep this to read-only ones |
| `--max-budget-usd 1.00` | Stop when estimated spend reaches this. It's Claude Code's own estimate, so treat it as a guard rail and not a bill |
| `--output-format json` | Gives you a result you can read in a script, plus the session id and cost |
| `--no-session-persistence` | Doesn't save the run as a chat you could resume. Good for jobs you'll never resume |
| `--model haiku` | A cheaper model, which is plenty for sorting and summarising |

Check the current list with `claude --help` before you rely on a flag. They change between versions. A run that
needs a permission it wasn't given is refused and doesn't hang, so a job that finds nothing and a job that was
blocked can look similar. That's one more reason rule 4 matters.

### The new-feature scan, with a retry

Networks and busy servers fail now and then, so the scan tries up to three times. Save as `feature-scan.sh`
(Mac, Linux, or Git Bash on Windows):

```bash
#!/bin/sh
# Look-only: reads the docs, writes one report file. Pass --dry-run to see what it would do.
OUT="$HOME/.claude/jobs/feature-scan-$(date +%Y-%m-%d).md"
LOG="$HOME/.claude/jobs/feature-scan.log"
NEEDS="$HOME/.claude/jobs/NEEDS-ATTENTION.md"
PROMPT="Read the Claude Code docs index at https://code.claude.com/docs/llms.txt and the release notes it links to. \
List what is new in the last two weeks that could replace a workaround, save usage, or make a rule of mine \
unnecessary. For each item give a one-line plain explanation and the page you read it on. If you could not open \
a page, say so. Do not change any file."

if [ "$1" = "--dry-run" ]; then
  echo "Would run claude -p with a read-only tool list, three tries, and write $OUT"; exit 0
fi

mkdir -p "$HOME/.claude/jobs"
for try in 1 2 3; do
  if claude -p "$PROMPT" --permission-mode dontAsk --allowedTools "WebFetch" "Read" \
       --max-budget-usd 1.00 --no-session-persistence --model sonnet > "$OUT" 2>> "$LOG"; then
    echo "$(date '+%F %H:%M') feature scan ok on try $try" >> "$LOG"; exit 0
  fi
  echo "$(date '+%F %H:%M') feature scan failed on try $try" >> "$LOG"
  sleep 120
done
echo "- $(date '+%F %H:%M') feature scan failed three times. See $LOG" >> "$NEEDS"
exit 1
```

Read the first report by hand and make sure it cites real pages. If it doesn't, the prompt needs work before you
trust the job.

### The other two

- **Morning brief.** One `claude -p` call, run on weekday mornings, with a prompt such as: "Read
  `NEEDS-ATTENTION.md`, the top entry of each `PROGRESS.md` in these folders, and the waiting list. Give me five
  lines: anything failed, anything waiting on me, anything that changed." Allowed tools are `Read` and `Glob`.
- **Spend-spike alert.** No Claude call needed. Run `python usage_report.py --compare --json` (see
  [Spending wisely](SPENDING-WISELY.md)), and have the wrapper add a line to `NEEDS-ATTENTION.md` when this week is
  well above last week.

The **"waiting on you" list** can be a plain script too. It searches your project folders for lines beginning with
`- Waiting on you:` (the `/wrap-up` skill writes them) and prints the ones that don't say "nothing."

## 6. How to schedule them

The first three run on your own computer, so pick the one that matches it. All three do the same job: start a
command at a set time. The fourth, cloud scheduled tasks, runs on Anthropic's servers and keeps going with your
computer off. The table at the end of this section helps you choose.

### Windows: Task Scheduler

Open PowerShell and run one command per job. This one starts the daily health check at 8:00 each morning:

```powershell
schtasks /Create /TN "Claude daily health" /SC DAILY /ST 08:00 /TR "\"C:\Python312\python.exe\" \"C:\Jobs\daily_health.py\" --check \"C:\Jobs\health_check.py\""
```

Change the paths to yours. For a job every two weeks, use `/SC WEEKLY /MO 2 /D MON`. Check it saved with
`schtasks /Query /TN "Claude daily health"`, and run it once now with `schtasks /Run /TN "Claude daily health"`.
You should see a new entry in the log file within a minute.

Two settings worth a look in the Task Scheduler window, on the task's Settings tab: **Run task as soon as possible
after a scheduled start is missed**, so a computer that was asleep still catches up, and **If the task fails,
restart every**. Scripts that call `claude` need your Claude sign-in, so keep the default of running only while you're
signed in.

### macOS: launchd

Save this as `~/Library/LaunchAgents/com.harbourpine.claude-daily-health.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.harbourpine.claude-daily-health</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/dana/.claude/jobs/daily_health.py</string>
    <string>--check</string>
    <string>/path/to/health_check.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict><key>Hour</key><integer>8</integer><key>Minute</key><integer>0</integer></dict>
  <key>StandardOutPath</key><string>/Users/dana/.claude/jobs/launchd.out.log</string>
  <key>StandardErrorPath</key><string>/Users/dana/.claude/jobs/launchd.err.log</string>
</dict>
</plist>
```

Load it and run it once to test:

```bash
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.harbourpine.claude-daily-health.plist
launchctl kickstart gui/$(id -u)/com.harbourpine.claude-daily-health
```

launchd has no "every two weeks." For the feature scan, schedule it weekly and have the script exit early if its last
report is under thirteen days old.

### The Claude desktop app's scheduled tasks

The desktop app can run a prompt on a schedule without any of the above. Per the
[scheduled tasks page](https://code.claude.com/docs/en/desktop-scheduled-tasks):

1. Open the **Code** tab and click **Scheduled** in the sidebar, then **New task**.
2. Give it a name and the instructions (the same prompt you'd give `claude -p`).
3. Under **Advanced settings**, turn on **Only on this computer**, and pick a **Local folder**.
4. Pick a schedule (hourly, daily, weekdays or weekly) and a permission mode. Choose the most limited one that works.
5. Click **Create**.

It only runs while the app is open and the computer is awake. A run missed while the computer slept gets one
catch-up when it wakes. That suits the prompt-based jobs (feature scan, morning brief). For a plain script like the
health check, Task Scheduler or launchd is steadier, since they don't need the app open.

### Cloud scheduled tasks (your computer can be off)

A cloud scheduled task runs a prompt on Anthropic's servers on a schedule, so it runs while your computer is off or
asleep. Per the [cloud scheduled tasks page](https://code.claude.com/docs/en/routines), there are three ways to make
one:

- **In Claude Code:** type `/schedule` and describe the job, for example
  `/schedule every Monday at 8am, read the Claude Code release notes and list what's new`. This needs you signed in
  with your claude.ai account. `/schedule list` shows your tasks, and `/schedule run` starts one now so you can test it.
- **On the web:** go to [claude.ai/code/routines](https://claude.ai/code/routines) and click **New task**.
- **In the desktop app:** the Code tab, then **Scheduled**, then **New task**. Leave **Only on this computer** off.

What a cloud task can reach, and what it can't:

| It can | It can't |
|---|---|
| Work on the GitHub repos you pick. Each run starts from a fresh copy, and any changes go on a branch whose name starts with `claude/` | Read files on your computer: your `~/.claude` folder, project folders that aren't on GitHub, or anything else local |
| Use the connectors from your claude.ai account, such as email or calendar | Run your local scripts, such as `health_check.py` or Vale |
| Run as often as once an hour | Run more often than once an hour |

A few things to know before you rely on one:

- It's on the Pro, Max, Ultra, Team and Enterprise plans. On Team and Enterprise, an owner has to turn it on.
- Every run uses your plan's usage, the same as a chat.
- Runs start in auto mode, which approves most actions without asking (see [Permissions](PERMISSIONS.md)). So
  remove every connector the job doesn't need, and put "report only: never send, post, delete or push" in the
  instructions unless you want it to act.
- It's a research preview, so the details may change. Check the page above before you build on it.

Of the six jobs, the **new-feature scan** is the natural fit: it only reads public pages. The **morning brief**
works if your `PROGRESS.md` files live in a GitHub repo. The health check, tidy report, spend alert and waiting
list all read files on your computer, so they stay local.

### Cloud or desktop?

| If the job... | Pick |
|---|---|
| Has to run while your computer is off or asleep | Cloud |
| Reads files on your computer, or runs a local script | Desktop app, Task Scheduler or launchd |
| Works from a GitHub repo and nothing else | Cloud |
| Needs to run more often than once an hour | Task Scheduler or launchd |
| Is a plain script with no Claude call, and you don't want it touching your plan usage | Task Scheduler or launchd |
| Is a prompt that reads public web pages, like the feature scan | Either. Cloud if you want it to run with the computer off |
| Is on a Team or Enterprise plan where cloud tasks aren't turned on yet | Desktop app |

For Dana, the daily health check runs in Task Scheduler on the shop computer, and the feature scan runs in the cloud
on Monday mornings, whether or not anyone's switched the computer on.

## 7. A short checklist before you trust a job

- [ ] It ran with `--dry-run`, and nothing was written.
- [ ] It ran once for real, and the log has an entry.
- [ ] You broke it on purpose (a wrong path) and a line appeared in `NEEDS-ATTENTION.md`. This is
      [house rule 5](HOUSE-RULES.md) applied to a job.
- [ ] Anything that calls Claude has a spend cap and a read-only tool list.
- [ ] It's in your rules ledger, with a review date. See the [learning loop](LEARNING-LOOP.md).
