# Spending wisely

Every paid Claude plan has a usage limit. Good habits stretch it a long way, and most of them make the work
better too, because a Claude that's reading less clutter pays more attention to your job.

Claims here about how Claude Code behaves link to [Anthropic's own docs](https://code.claude.com/docs).
Features move quickly, so trust those pages over this one if they ever disagree.

## The one idea behind all of this

Claude Code [sends your full conversation with every request](https://code.claude.com/docs/en/costs). Repeated
parts are charged at a cheaper rate, but they still count. So a one-line question at the end of an all-day chat
uses more of your plan than the same question in a fresh one.

Picture a suitcase you carry to every meeting. Each file you open and each long answer goes in, and it keeps
getting heavier until you empty it.

## Habits that save the most

### One job per chat

Finish a job, type `/wrap-up`, then `/clear` and start the next one. Clearing
[costs nothing](https://code.claude.com/docs/en/best-practices), and the next job stops paying for the last one's
history. Your notes are in `PROGRESS.md`, so the new chat still knows where you were.

Quick follow-ups on the same job can stay put. Starting over has a small cost of its own.

### Say exactly what you want

"Improve my website" sends Claude off to read everything. "On the chair repair page, change the button to 'Send
photos of my chair'" gets one file opened and one line changed. Anthropic's docs
[say the same](https://code.claude.com/docs/en/costs): vague requests cause broad scanning.

Four things to include when you can: the page or file, what's wrong, what you'd like instead, and how you'll know
it worked.

### Read once

A file Claude has opened is already in the chat. Asking it to "read it again to be safe" puts a second copy in the
suitcase. Re-open a file when it has changed, or when a long chat has been shortened since.

For a very long document, ask for the part you need: "Find the section on delivery times" is plenty.

### Stop early

If Claude heads the wrong way in the first minute, press Esc and say so. If you've corrected the same thing
twice and it's still wrong, the docs suggest [clearing the chat and writing one better
request](https://code.claude.com/docs/en/best-practices) that includes what you learned. A third correction mostly
adds to a pile that already has two failed tries in it.

### Keep your rules short

Your `CLAUDE.md` file loads at the start of every chat, so each line in it gets paid for every time. Anthropic
suggests [keeping it under 200 lines](https://code.claude.com/docs/en/costs) and moving instructions for a single
kind of job into a skill, which loads only when it's used.

## The right model for the job

Type `/model` to switch. Here's the short version of
[Anthropic's guidance](https://code.claude.com/docs/en/model-config), with examples of my own:

| Model | Good for | An everyday example |
|---|---|---|
| Haiku | Simple jobs where speed matters | Sort this list by town |
| Sonnet | Lighter work with clear edges | Change the opening hours on every page |
| Opus | Complex work with several steps | Plan and write the new service page |
| Fable | The hardest, longest jobs | A huge job with no clear starting point |

Check before you pick Fable. Depending on your plan it can be billed to usage credits on top of your plan, and the
`/model` menu tells you when that applies.

There's also `/effort`, which sets how hard Claude thinks before it answers. Lower is quicker and lighter. Raise it
when a mistake would be expensive or the details are easy to miss.

A light model on a hard job can cost you twice, because you end up doing it again. The top model on a simple list is
waste in the other direction.

Most helpers in this stack are set to Opus, and the ones that mostly measure or build to a clear spec are set to
Sonnet. You can ask the setup expert to change that.

## Helpers: when they earn their keep

Each helper [works in its own separate space](https://code.claude.com/docs/en/sub-agents) and sends back a
summary. Its requests still count toward your usage.

**Use a helper when:**

- The job would fill your chat with stuff you'll never read, like searching forty pages for an old phone number
- You want a fresh pair of eyes on finished work
- It needs a specialist and has a clear finish line

**Skip the helper when:**

- It's a two-minute job. A helper [has to gather the background first](https://code.claude.com/docs/en/best-practices),
  which can make it slower than doing it on the spot
- You'll be going back and forth on the details

### Keep the brief short and complete

A helper starts without your chat. Give it the goal, the done test, the names of the files to read and what to
bring back. Point it to a file and let it open the file. Pasting the whole thing in means paying for it twice.

Ask for a short answer, too. "Tell me pass or fail, and the one thing to fix" comes back as a few lines.

## When a crowd of helpers is worth it

Claude Code can run a big batch of helpers from one plan. Anthropic calls these
[dynamic workflows](https://code.claude.com/docs/en/workflows). They're handy, and the docs warn that one run can
use meaningfully more of your plan than doing the same job in a chat.

**Worth it** when you've got many separate items of the same kind: check sixty product pages for wrong prices, or
read thirty customer interviews and pull out the complaints.

**Skip it** for:

- One page, one post or one decision
- Steps that depend on each other, where everyone would be waiting in line anyway
- Anything that comes down to taste. Twelve helpers designing one poster tends to give you twelve average posters

If you do run one:

1. Get the brief right first. Every helper works from the same one, so a mistake in it is repeated by all of them.
2. Try it on two or three items. Read those results properly.
3. Have one helper write the plan and one pull the results together.
4. Use a lighter model for the sorting and gathering, and a stronger one for the judging.

## Where not to save

Cutting these feels thrifty, and then you pay for the job twice:

- The fact check on anything the public will read
- Looking at a page on a phone before it goes live
- The blind comparison on work that carries your name
- The second round of design

## See where it's going

- `/usage` shows how much of your plan you've used. On paid plans it also suggests what to change.
- `/context` shows what's filling up the current chat.

Have a look once a week. If one habit is eating your plan, it's usually easy to spot there.

## Watching spend over time

A habit that works today can slip by spring. These five checks catch the slow drift, and a sudden jump, early.

### A weekly baseline

Once a week, look at how much you used and write the number down. After a month you know what a normal week looks
like for you, and that's what makes an odd one visible. The `guardrails` skill has a small program for it, which adds up
tokens from the chats on your computer and prints counts only:

```bash
python usage_report.py --days 7
```

Ask Claude where the guardrails skill's `scripts` folder is on your computer if you're not sure.

### A spike threshold

A baseline is only useful if something tells you when you've left it. Add `--compare` and it sets the last seven
days against the seven before:

```bash
python usage_report.py --compare
```

```txt
Tokens in the last 7 days: 3,333
Tokens in the 7 days before: 1,111
This week is 3.0x last week.
  shop                                                   3,333           1,111
SPIKE: this week is at least 2x last week. Check /usage and the biggest project above.
```

The default threshold is two times last week. Raise it with `--spike-at 3` if you have naturally lumpy weeks, or
lower it if you want to hear sooner. With a spike it exits with `1`, so a [scheduled job](SCHEDULED-JOBS.md) can pick
it up. If last week was empty, it says there's no baseline yet and never calls it a spike. The numbers cover only
what Claude Code hasn't cleaned up yet, 30 days by default.

### An audit of re-reads

The same file read again and again in one chat is the most common quiet waste. Once a month, pick your busiest chat and
look at which files it opened more than once. Ask Claude: "List every file you read more than once in this chat and
why." Usually the answer is "it was changed in between" (fine) or "to be safe" (waste). The `read-once` guard in the
[guards guide](../plugins/jonahs-stack-expert/skills/guardrails/references/GUARDS.md) stops the second kind
automatically, if you turn it on.

### Context-size checkpoints

Don't wait until a chat is slow to deal with its size. Pick two points in a long job, and at each one run `/context`:

1. **About halfway through the room.** Finish the step you're on, then save your notes: ask for a short entry in
   `PROGRESS.md` of what's done and what's next.
2. **When it's nearly full.** Close the job with `/wrap-up`, then `/clear` and continue in a fresh chat from the
   notes.

Saving first is the point. Clearing without notes loses the thread, and then you pay to rebuild it.

### The cheap model for lookups and sorting

Finding, counting, sorting and reading something back don't need your strongest model. Run them on a light one:
`/model` in a chat, or `model: haiku` in a helper that only does that kind of work. Keep the stronger models for
judgment: writing, planning, checking. The table above has the details. Before you downgrade anything that matters,
run the same job both ways once and compare the results. If the light model's answer is as good, you've saved
something for free. If it's worse, you've learned that for a few cents.
