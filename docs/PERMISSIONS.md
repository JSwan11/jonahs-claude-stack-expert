# Permissions and auto mode

Every time Claude Code wants to edit a file or run a command, something decides whether it goes ahead. That
something is the permission mode. This page explains auto mode, which cuts down the "can I do this?" pop-ups, and
lists the other modes so you can pick the one that fits.

Everything here comes from the [permission modes page](https://code.claude.com/docs/en/permission-modes). The
examples use Harbour & Pine, a made-up furniture repair shop run by Dana.

## Auto mode in plain words

In auto mode, a separate check looks at each action before it runs and decides whether it's safe to go ahead
without asking you.

**It approves on its own:**

- Anything that only reads: opening files, searching, listing folders.
- Edits to files inside the project folder you're working in.

**It blocks, or stops to ask you:**

- Risky moves, such as force-pushing over someone's work on GitHub, piping a download straight into a shell,
  deploying to a live site, or sending your data somewhere outside.
- Anything you've set an "ask" rule for, like sending an email through a connector.
- Big deletions.

If it blocks three actions in a row, or twenty in one chat, it pauses and hands the decision back to you.

The docs are plain about the limit: auto mode **doesn't guarantee safety**. It's a careful second pair of eyes, and
it can still get one wrong. Keep your "ask" rules for anything that sends, posts or deletes, and don't use it in a
folder where one wrong edit would really hurt.

## Turning it on

- **For now:** press **Shift+Tab** to move through the modes until it says auto.
- **For one chat started from the terminal:** `claude --permission-mode auto`.
- **As your default everywhere:** add this to `~/.claude/settings.json`, the settings file in your home folder,
  keeping everything already there:

```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

That only works in your home folder's settings file. A project's own `.claude/settings.json` can't switch it on.

On Claude Code 2.1.283 and later, the terminal and VS Code already start in auto mode when nothing else is set. If
you'd rather Claude asked first, set `"defaultMode"` to `"default"` instead. Auto mode works with the newer models:
Opus and Sonnet 4.6 or later, Haiku 5.5 and Fable.

## What this plugin does about it

The setup in this plugin never switches auto mode on, or changes your permission mode at all, without asking you
and getting a clear yes. It sets `"default"` so Claude keeps asking until you decide, explains what auto mode would
change, and tells you how to undo it. It never sets the mode that skips every check.

## The other modes, one line each

| Mode | What it does |
|---|---|
| `default` (Manual) | Asks you before edits and commands. The safest place to start |
| `acceptEdits` | Makes file edits without asking, and still asks before commands |
| `plan` | Looks around and writes a plan, and changes nothing |
| `auto` | A separate check approves safe actions and blocks risky ones, as above |
| `dontAsk` | Refuses anything that would normally ask. Made for jobs that run with nobody there (see [Scheduled jobs](SCHEDULED-JOBS.md)) |
| `bypassPermissions` | Skips every check. Only for a throwaway container or virtual machine, never your own computer |

## A quick example

Dana's tidying the product pages on her shop's site. In auto mode, Claude reads the pages and fixes the typos
without stopping to ask each time. When it gets to "publish the changes to the live site," auto mode stops and asks
her first, which is exactly where she wants to be asked.
