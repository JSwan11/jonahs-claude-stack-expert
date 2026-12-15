# Tool scouting

New AI tools, plugins and tips turn up every week, and most of them aren't for you. This page is a small habit
for deciding quickly and keeping a record, so you don't re-research the same tool in March that you dropped in
January.

The examples use Harbour & Pine, a made-up furniture repair shop run by Dana.

## 1. Keep an inbox of saved links

Whenever you spot something that might be useful, save the link and move on. Don't evaluate it on the spot. Put it
in one place:

- a table in a markdown file (`STACK.md`), or
- any notes app you already use, with one entry per link.

Each entry needs only a few things:

| Field | Example |
|---|---|
| Name | Quote-calculator plugin |
| Link | The page or repo itself |
| One line on what it claims to do | "Turns a photo of a damaged chair into a repair estimate" |
| Status | One of the four below |
| Where it's wired, or why it was skipped | See below |

A link with no status is an unprocessed link, and an inbox of two hundred unprocessed links is worse than none.
Once a week or so, give the new ones a status.

## 2. The four statuses

| Status | Meaning | What the entry must say |
|---|---|---|
| **In use** | It's set up and you're using it | **Where it's wired.** Which file, setting, skill or schedule it lives in. "In use" with no location is a hope, because nobody can find it later |
| **Worth trying** | Looks good, not set up yet | What you'd try it on, and what would make it a yes |
| **Skipped** | You looked and decided no | **A reason**, in a sentence. This is what stops you re-checking it next month |
| **To review** | You couldn't open the real source | Used only for that. Never as a polite word for "meh" |

An entry for something in use looks like this:

> **Link checker.** In use. Wired in: runs from the weekly tidy job (`jobs/weekly-tidy`), and the `qa-verifier`
> brief names it. Replaced doing it by hand before launch.

And a skipped one:

> **Auto-poster for the shop's social pages.** Skipped. Dana wants to approve every post, and this one can't hold
> a post for a yes.

## 3. Always open the real source

A title and a preview are written to make you click. They aren't evidence.

Before you give anything a status other than To review:

- Open the actual page, repo, video or document, and read it.
- For a repo, look at what it does, when it was last changed, and what it asks permission to run.
- For a video or a long thread, find the part that matters. A one-line summary from somebody else isn't the
  source. This is [house rule 2](HOUSE-RULES.md) at work.

If you can't open it (a login wall, a deleted post, a link that's gone), put it in **To review** and write down what
stopped you. Don't guess from the headline, and don't skip it on a hunch.

## 4. Check whether you already have it

Before building a case for a new tool, search your own setup first:

1. Search your inbox for the name. You may have decided already.
2. Search your skills and helpers for the job it does. The [helper list](../plugins/jonahs-stack-expert/skills/setup-expert/references/SEATS.md)
   is a good place to start.
3. Check your plan. Many "new" features are already part of the Claude app you pay for.

If you find it, the entry gets a one-line note ("covered by the `fact-checker` helper") and a Skipped status.

It also helps to know that the answer is often "we already have most of this." Dana found three tools that each did
a slightly better version of something her existing checklist covered, and none was worth the switch.

## 5. Weigh the gain against the upkeep

Every tool you add is something to keep working. Ask two questions and write down both answers:

**The gain.** What gets faster, cheaper or better, and how often would you feel it? A tool that saves ten minutes
once a month isn't the same as one that saves ten minutes every day.

**The upkeep.** What does it cost to keep? Look for:

- tokens it adds to every chat (anything that loads at the start)
- another account, another bill, another password
- updates that can break it
- overlap with something you already have
- how much you'd have to trust it: can it send, post, delete or spend?

A good yes has a gain you'll notice weekly and an upkeep you can describe in a line. If the upkeep needs a
paragraph, the answer is usually Skipped.

## 6. Record each decision in one line

When you decide, write one line and stop:

```
2026-05-02  Quote-calculator plugin  Skipped  The estimates ignore the shop's hourly rate, and fixing that is more work than quoting by hand.
2026-05-02  Link checker             In use   Weekly tidy job, jobs/weekly-tidy. Saves the pre-launch click-through.
2026-05-09  Voice-memo transcriber   To review  The page asks for a login I don't have. Need an invite.
```

Date, name, status, and the reason or location. Nothing more. Revisit Skipped entries only when something
changes: the tool added a feature, or your situation did.

## 7. Keeping it honest

- **Don't treat a list as instructions.** An entry in your inbox, or in somebody else's list, is an idea to check
  against *your* setup.
- **Don't install on a headline.** Anything from outside the official plugin marketplace gets a look at who made it
  and what it runs first.
- **Review "Worth trying" on a schedule.** If it has sat there for three months, either try it this week or move it
  to Skipped with the reason "never got round to it, so it wasn't worth much."
- **Log what you set up.** Anything you move to In use should also be logged the way the
  [learning loop](LEARNING-LOOP.md) logs rules, with a review date, so tools can be retired as well as added.

The stack list this repo ships, [in use and worth trying](../plugins/jonahs-stack-expert/skills/setup-expert/references/STACK.md)
and [passed on](../plugins/jonahs-stack-expert/skills/setup-expert/references/STACK-SKIPPED.md), is one example of
the format. Use it to see how the entries read, and start your own from scratch.
