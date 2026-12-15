# The learning loop

A setup that never changes gets worse, because your work keeps changing around it. This page is about the slow
part of quality: what you do after a mistake gets through, and how you keep your rules from piling up until
nobody reads them.

The idea fits in one line: **every missed bug becomes a test or a rule.** Fix the thing, then fix the reason it
got through.

The examples use Harbour & Pine, a made-up furniture repair shop run by Dana.

## 1. The corrections log

Keep one plain file, `CORRECTIONS.md`, in the project folder (or one in your account-wide folder for lessons that
hold everywhere). Each entry has three parts:

| Part | What goes in it |
|---|---|
| Date | When you found out |
| What went wrong | One or two sentences, in plain words. The facts, no blame |
| The rule or test that now stops it | The specific thing you added. If you can't name one, the entry isn't finished |

An entry looks like this:

```
### 2026-03-09
Went wrong: The repair page said "same-day quotes," but Dana's shop only does that Monday to Wednesday. A customer
turned up on a Friday.
Now stops it: Rule 12 in CLAUDE.md, "Every promise about timing gets checked against the opening hours page."
The fact checker's done-test now includes it.
```

The third line is the one that matters. A log full of "went wrong" and no fix is a diary. A log where every entry
points to something that now runs is a safety net.

## 2. Every missed bug becomes a test or a rule

When a mistake gets past your checks, there are two honest ways to close it:

- **A test**, when a program or a checker can catch it every time. A link checker, a script that counts the words
  in a headline, a check that every price on the page appears on the price list.
- **A rule**, when it takes judgment. "Read the whole file before you quote it." "Never promise a date without
  checking the calendar."

Prefer the test. A rule depends on someone remembering it, and a test doesn't. If you can only make a rule, give
it a way to be checked (see the ledger below), so it doesn't turn into wishful thinking.

Fix the instance first, then the cause. If you only fix the page, the same mistake turns up on the next page.

## 3. The rules ledger

Rules pile up. After a year you have sixty, and half of them are about things that no longer happen. A ledger keeps
them honest. It's a table with four columns, kept at the bottom of your `CORRECTIONS.md`:

| Rule | How it's checked | Review date | Keep or retire |
|---|---|---|---|
| Every timing promise is checked against the opening hours page | The fact checker's done-test, line 4 | 2026-06-09 | Keep |
| Photos are resized before they're uploaded | A script that flags any image over 500 KB | 2026-04-01 | Retire: the site now does it by itself |
| Quotes go out with the materials list attached | Nobody checks it | 2026-04-15 | Needs a check, or it goes |

"How it's checked" is the column that hurts. If the answer is "nobody checks it," the rule is a hope. Either give
it a check or let it go.

## 4. A 30-day trial for new rules

New rules begin as trials. When you add one, write the date and the words "trial until" a month later.

At the end of the trial, ask three things:

1. Did it fire? Did it catch or prevent anything in the last thirty days?
2. Did it get in the way? Did it slow the work down for no gain?
3. Can it be checked by something other than memory?

If it earned its place, mark it Keep and set a longer review date. If it never fired, or it cost more than it saved,
retire it. A trial that quietly turns permanent because nobody looked is how a rule file ends up at 400 lines.

## 5. A monthly pass to retire rules

The weekly checkup already lists each rule whose 30-day trial has ended, so that call gets made on time. The monthly
pass is the deeper tidy. If you keep the ledger, it lives at the bottom of `CORRECTIONS.md`, so there's still one file.

Once a month, take ten minutes and go through the ledger:

- Retire any rule whose review date has passed and which has never caught anything.
- Merge two rules that say the same thing.
- Cut a rule that a test now covers. The test is the stronger guard.
- Shorten wordy ones. Your `CLAUDE.md` loads into every chat, so each line costs you each time. The
  [spending guide](SPENDING-WISELY.md) has the numbers.

Retiring a rule is a normal outcome. Move it to an `_old` file with the date and the reason, so you can bring it back
if the mistake returns.

## 6. A short running defect log

The corrections log is for lessons. A defect log is for spotting patterns. Keep it as one line per slip, no more than
that:

```
2026-03-09  timing promise  fact check missed it     -> rule 12
2026-03-14  broken link     checker skipped /prices  -> test now includes the prices page
2026-03-22  timing promise  new landing page         -> same rule caught it before launch
```

Skim it at the monthly pass. The same label showing up three times means the fix isn't working, or it isn't
reaching every place it should. Two entries for different causes are just life. Three for the same cause is a
problem you can name.

When a defect is a slip in the *checking*, as opposed to the work, say so. "The checker passed a file it couldn't
read" is a different class of problem from "the page had a typo," and it needs a different fix. [House rule
6](HOUSE-RULES.md) covers that one.

## How it fits in with the rest

- The [quality checks](QUALITY-CHECKS.md) are what runs on each job. This loop is what keeps those checks current.
- The plugin ships the short version of this page as the wrap-up skill's
  [references/LEARNING.md](../plugins/jonahs-stack-expert/skills/wrap-up/references/LEARNING.md). `/wrap-up` offers to
  log the lesson at the end of a job, while you still remember what happened, and the weekly checkup the setup expert
  builds lists every rule whose trial date has passed, so the keep-or-retire step actually happens.
- The [house rules](HOUSE-RULES.md) are a starting set. Yours will grow from here, and some of them will be
  retired.
