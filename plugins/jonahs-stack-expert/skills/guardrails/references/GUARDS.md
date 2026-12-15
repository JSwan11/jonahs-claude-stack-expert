# The guards: what they do and what they miss

Five small programs Claude Code runs at set moments: before a command, after a read, when a reply ends. Each one watches
for one kind of mistake. They're all off until you switch them on with `guards.py on <name>`.

**Please read this first.** These guards catch honest mistakes, the kind Claude makes when it's moving fast. They aren't
a security boundary. Anything that really must not happen belongs in Claude Code's own permission rules, a sandbox, or
the protection your Git host offers. Each section below lists what that guard misses.

**A guard that breaks lets the work go ahead.** If a guard crashes, gets input it doesn't understand, runs out of time
or has been deleted, the action carries on and you may see a one-line notice. Each hook starts its guard through a few
lines that turn any failure into a plain error, because Python's own "file not found" exit code (2) is the code Claude
Code reads as "block this". A crash also adds one line to `guardrails/errors.log` in your Claude Code folder: the time,
the guard, the kind of error and where. Never the content.

## secret-guard

**Stops:** a `git commit` when a line it would add looks like a live key or password.

**How it decides:** it works out what the commit would actually hold. It copies Git's staging list (the index) to a temp
folder and replays the command's own `git add`, `git rm --cached` and `git commit -a` or `git commit <files>` on that
copy, so a key added in the same command is caught. Your repo, its index and its history aren't touched. Then it reads
only the lines the commit adds, so a key that's already in your history doesn't block every commit after it.

It looks for the shapes of common keys (Anthropic, OpenAI-style `sk-` keys, GitHub, GitLab, Slack, AWS, Google, live
Stripe keys, npm, SendGrid, Hugging Face, DigitalOcean, Shopify, Telegram), private key files, web addresses with a
password in them, and random-looking values given a secret's name, such as `API_TOKEN=` followed by 30 jumbled
characters. It also reads the commit message.

**What you see:** the file and line, the kind of key and a short id. Never the value, not even part of it. Claude is
told to take the value out, read it from an environment variable or an ignored file, and tell you if it needs replacing.

**Lets through:** placeholders (`your-api-key-here`, `xxxx`, values with "example" in them), local database addresses,
checksums, lockfile hashes, long names in code, and anything already committed. A real false alarm can be allowed by
adding its id to `.secret-guard-allow` at the top of the repo, with a reason. Claude is told to ask you first.

**Misses:**
- Commits that don't come from Claude's own shell: your editor, your terminal, a script, a release tool.
- Passwords a person made up (`Winter2024!`) and any key with a shape it doesn't know.
- Files written by the same command that commits them, because they aren't on disk yet when it checks.
- Files Git treats as binary, including UTF-16 text (Windows PowerShell 5.1's `>` writes UTF-16).
- A commit message read from a file with `-F`.
- Anything already committed and pushed later. It checks commits, not pushes.
- Very large commits: it gives itself 20 seconds, then judges what it has read.

## danger-guard

**Stops:**
- force pushes (`git push --force`, `-f`, `+branch`, `--mirror`). `--force-with-lease` goes through.
- `git reset --hard`, `git checkout .`, `git restore .`, `git checkout -f`, and `git clean -f` with no files named.
- `git stash` (everything except `list` and `show`), and `--autostash`.
- deleting a folder and everything in it (`rm -r`, `Remove-Item -Recurse`, `rd /s`, `find -delete`, `xargs rm -r`) when
  the folder is a whole drive, a system folder, your home folder or one of its main folders, the project, a folder that
  holds the project, the project's `.git`, an unnamed `*` or `.` in whatever folder Claude happens to be in, or a path
  that starts with a variable that could be empty (`"$DIR"/*`).
- stopping programs by name (`pkill`, `killall`, `taskkill /IM`, `Stop-Process -Name`, `kill $(pgrep ...)`), which also
  closes the ones other chats and you are using.

**What you see:** what the command would have done, and what to do instead. For a stash, that's committing to a branch.
For a force push, it's `--force-with-lease`. For a delete, it's naming the exact folder or writing `${NAME:?}` so an
empty variable stops the command. If you really want the command, type it yourself with `!` in front.

**Lets through:** the same commands aimed at something specific (`rm -rf ./dist`, `cd build && rm -rf *`,
`find . -name '*.pyc' -delete`, `kill 4312`, `lsof -ti :3000 | xargs kill`), and every command that only mentions a
dangerous one: commit messages, `echo`, `grep`, heredoc text.

**Misses:**
- What's inside scripts, aliases and functions. `./cleanup.sh` runs unread.
- The value of a variable, beyond the empty-variable check above.
- The same damage done another way: a Python one-liner that deletes files, `git branch -D`, `dd`, a database `DROP`,
  `docker system prune`. Only the commands listed above are checked.
- `cd somewhere; rm -rf *` written with `;` rather than `&&`. If the `cd` fails, the delete runs where Claude already was.

## read-once

**Stops:** Claude rereading lines that are already in the chat when the file hasn't changed since.

**How it decides:** after each read that works, it notes which lines were shown, plus the file's size and time of last
change. Before a read, it refuses once if every line asked for has already been shown and the file is the same.
Compacting or clearing the chat forgets everything, since the chat no longer holds those lines. Each helper keeps its
own list.

**What you see:** a short note telling Claude the lines are already above, and how to get a different part.

**Lets through:** the first read, a read of new lines, any read after the file changes, pictures and PDFs, and a second
ask for the same lines straight after a refusal. That last one matters: Claude Code can quietly drop old results from a
long chat, and no hook hears about it, so Claude has to be able to say "I really don't have it any more".

**Misses:**
- A file edited without its size or time changing (rare, but possible with some tools).
- A file read through the shell with `cat` or `Get-Content`. It only watches the Read tool.

## proof-guard

**Stops:** a reply that says something was saved, committed, pushed or tested when the chat shows no command that did it.
It sends the reply back once.

**How it decides:** it reads the reply for plain claims such as "pushed to main", "all tests pass" or "I've saved the
list". Questions, plans, "not yet", "if the tests pass", code blocks and quotes aren't claims. Then it reads the chat's
transcript, and its helpers' transcripts, for a command that worked: a `git push` since the last commit, a `git commit`,
a test run that passed and came after the last code edit, any write for "saved", anything run or opened for "tested".
Commands you ran yourself with `!` count, and so do background runs once they've finished.

**What you see:** the reply comes back with one line saying which claim had no proof. Claude either does the thing and
checks the result, or rewords the reply. It never sends the same turn back twice, so it can't loop, and Claude Code
also stops any hook that keeps sending replies back.

**Misses:**
- Claims worded another way: "it's live", "deployed", "done". It reads English, and only these few verbs.
- Work done where it can't see: another terminal, another chat, inside a script. It will question a true claim like
  that once, and Claude can say so and finish.
- Which file was saved, or which repo was pushed. Any write counts as saving, and a push in one repo counts for all.
- Chats with transcripts over 80 MB, which it skips rather than slow you down.

## loop-breaker

**Stops:** nothing. It adds a note when the same tool call has failed three times since your last message, and again at
six, nine and so on, so Claude tries something different or tells you what's going wrong.

**How it decides:** it counts failures of the exact same call, ignoring its description and timeout. The count starts
again when the call works, when you send a message, and separately for each helper.

**Misses:**
- A retry with a small change counts as a new call.
- Calls a hook or a permission rule refused. Claude Code doesn't report those as failures, so they aren't counted.

## A ready-made deny list

The guards read commands and think about them. Claude Code's own permission rules are simpler and stricter: a command
that matches a deny rule never runs, whatever the guard decides. Using both is better than either one. This is a
starting list for the five commands that cause the most regret: force pushes, hard resets, `git clean -fdx`, deleting
broad folders, and `git stash`. Add it to the `permissions` block of your `settings.json`, keeping anything already
there:

```json
{
  "permissions": {
    "deny": [
      "Bash(git push --force*)",
      "Bash(git push * --force*)",
      "Bash(git push -f*)",
      "Bash(git push * -f)",
      "Bash(git push * -f *)",
      "Bash(git reset --hard*)",
      "Bash(git clean -fdx*)",
      "Bash(git clean -xfd*)",
      "Bash(git clean -fd*)",
      "Bash(git stash *)",
      "Bash(rm -rf /*)",
      "Bash(rm -rf ~*)",
      "Bash(rm -rf $HOME*)",
      "Bash(rm -rf .)",
      "Bash(rm -rf ..*)",
      "Bash(rm -rf ./*)",
      "PowerShell(Remove-Item -Recurse*)",
      "PowerShell(Remove-Item * -Recurse*)"
    ]
  }
}
```

If you ask Claude to add it, it should back up `settings.json` first and check the file still parses afterwards.

What to know before you rely on it:

- **It matches the way a command is written.** The rule syntax is in the
  [permissions docs](https://code.claude.com/docs/en/permissions). `rm -fr`, `rm -r -f`, `git -C . push --force` and
  `bash -c "..."` all get past a pattern written for the usual spelling. The `danger-guard` above catches more of
  those. Neither catches everything.
- **`--force*` also blocks `--force-with-lease`**, which is the safer way to force a push. If you want that one allowed,
  remove the first two lines and rely on `danger-guard` for the rest.
- **`git stash *` blocks every stash command**, including looking at your stashes. That's the intent. Commit to a branch
  instead.
- **A deny rule can't be overridden by an allow rule.** If you need one of these commands for real, type it yourself in
  the chat with `!` in front.
- **Check it.** Ask Claude to run `git push --force` in a scratch folder with no remote. You should see a refusal that
  names the rule, and nothing should run.

## Two optional ideas

Neither is switched on or shipped here. They're worth knowing about if the mistakes they prevent have happened to you.

**A pre-commit text check.** Git can run a small script before every commit and stop the commit when it fails. A
simple one looks through the lines you're about to add for words or phrases you never want in your writing, such as
the filler that makes copy sound like a machine. Save this as `.git/hooks/pre-commit` in a project and make it
executable (`chmod +x .git/hooks/pre-commit`):

```sh
#!/bin/sh
# Stops a commit when a line it adds uses a word on your banned list. Edit the list to suit you.
BANNED='synergy|game-changer|cutting-edge'
HITS=$(git diff --cached -U0 -- '*.md' '*.txt' '*.html' | grep '^+' | grep -v '^+++' | grep -iE "$BANNED")
if [ -n "$HITS" ]; then
  echo "Commit stopped. These added lines use words on your banned list:"
  echo "$HITS"
  echo "Fix them, or commit with --no-verify if you really mean it."
  exit 1
fi
```

It only sees commits made through Git on that computer, and anyone can skip it with `--no-verify`. It's a tripwire
for habits, nothing stronger. The Vale writing checker mentioned in [the quality checks](https://github.com/JSwan11/jonahs-claude-stack-expert/blob/main/docs/QUALITY-CHECKS.md)
does the same job with proper rules, if you'd rather run that.

**"A design brief needs a named bar."** The [quality checks](https://github.com/JSwan11/jonahs-claude-stack-expert/blob/main/docs/QUALITY-CHECKS.md) explain why a design
job should name one real example to beat. A guard could enforce that: before a design helper starts, check the brief
for a line that begins `Bar:` followed by a web address or a file, and stop with a one-line message if it's missing. It's
a text check on the brief and nothing more, so it can't tell whether the example is a good one, only that you picked
one before starting. Most people do fine with the habit and don't need the program.

## Where things live

Everything goes in a `guardrails` folder inside your Claude Code folder (`~/.claude`, or wherever `CLAUDE_CONFIG_DIR`
points):

- `bin/` holds copies of the guard scripts, so a plugin update can't pull them out from under your settings.
- `state/` holds each guard's small notes per chat, under hashed names. Notes older than a week are cleared.
- `errors.log` holds one line per guard crash, with no content.
- `places.json` lists the settings files the guards were added to, so `off all` knows when the scripts can go.
- `backups/` holds the backups of project settings files. Backups of your own settings file sit next to that file.

`guards.py off all` removes `bin`, `state`, `errors.log` and `places.json` once no settings file uses the guards. Backups
stay until you delete them.

## What they need

- Python 3.8 or newer, and nothing else. They don't use the network and send nothing anywhere.
- Git, for secret-guard.
- A Claude Code version whose hooks take an `args` list (the exec form in the hooks reference). The guards are written
  for the hook input and output described at https://code.claude.com/docs/en/hooks.

## The two read-only tools

`health_check.py` checks a setup and changes nothing. It flags a CLAUDE.md over 200 lines or 40,000 characters, skill and
agent headers that won't load properly (no opening `---`, never closed, an unquoted colon, a missing name or
description), hooks pointing at files that don't exist, settings files that aren't valid JSON, and two skills or agents
with the same name. It prints file paths and names, never file contents or hook commands. It can't check hooks that
need a variable it doesn't know, or anything about MCP servers.

`usage_report.py` adds up tokens from the transcripts on your computer, by project, and main chat against helpers. It
counts each reply once by its id, prints counts only, and can only see what Claude Code hasn't cleaned up yet (30 days
by default).
`--compare` sets the last 7 days against the 7 before and flags a spike (it exits with 1 when this week is at least twice
last week, or whatever `--spike-at` says).

## How they were tested

`tests/test_guards.py` at the top of this repo runs every guard as its own process, the way Claude Code does, with the
input shapes from the hooks reference. It uses real temp folders, real Git repos and a fake home folder, and includes
ordinary work each guard has to let through. It doesn't run the guards inside a live Claude Code chat. That's what
step 7 of the skill is for.
