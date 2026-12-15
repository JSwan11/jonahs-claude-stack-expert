# Quality checks

AI work is usually fine. It's tidy, the grammar's right and nothing jumps out. That's what makes it risky,
because an invented number looks exactly as confident as a real one, and a forgettable page looks finished.

These checks exist to catch that. Each one asks a single question, and each one can say no.

## Every check on one page

| Check | What it catches | Who runs it | What a fail looks like |
|---|---|---|---|
| Done test | Work that answers a different question from the one you asked | Claude or the maker, before handing over | "The brief asks for a phone number on the first screen. It's at the bottom." |
| Opening the file | Reports of work that didn't happen | The chat that gave out the job, or `team-lead` | "The report says three pages changed. Two did." |
| Fact check | Claims, numbers and promises nobody can back up | `fact-checker` | `REFUSED`, with the line and the reason |
| Opening line | Headlines and first lines that name a topic and stop there | `gauntlet-critic`, scoring with the `hook-ladder` skill | A blind score under 8 out of 10, or one that doesn't beat the old line |
| Writing check | Copy that sounds like a machine | The `humanizer` skill, with a free tool called Vale if you've installed it | A list of lines, each with the rule it broke |
| Design rules | Weak hierarchy, cramped spacing, unreadable text | The designer first, then `design-critic` | The broken rule, the spot on the page, how serious it is |
| Accessibility | People who can't use the page with a keyboard, a screen reader or low vision | `accessibility-auditor` | "The menu can't be opened without a mouse." |
| Speed | Pages people leave before they load | `web-performance-auditor` | A measured load time over the target, and the file causing it |
| Does it work | Broken forms, dead links, sideways scrolling on phones | `qa-verifier` | `FAIL`, with the address, the screen size and the steps to see it |
| Is it really done | "Finished" work with missing requests or placeholder text | `reality-checker` | `NEEDS WORK`, with screenshots and the exact fixes |
| Blind comparison | Work that's acceptable and forgettable | `gauntlet-critic` | "Reference still wins", and the single biggest gap |
| Save check | Work that only exists in the chat | `/wrap-up` | `NOT YET`, with what's missing |

Most jobs need three or four of these. A typo needs one. Please don't run all twelve on a typo.

## Checks for particular kinds of work

| If the work involves | Bring in |
|---|---|
| Canadian tax or payroll | `small-business-accountant-canada`, then your own accountant before you file anything |
| A spreadsheet that a decision rests on | `financial-model-reviewer` |
| Marketing texts | `sms-compliance-specialist` |
| Something going to a printer | `print-production-specialist` |
| Forms, waivers and agreements for community groups | `youth-sport-compliance`, then a lawyer |
| A big choice that crosses price, people and delivery | the `expert-panel` skill |

These helpers find problems and explain them. They don't replace a professional who signs their name to something.

## Why the maker never grades their own work

Think about proofreading your own email. You read what you meant to write, so the missing word slides right past
you. The person you send it to spots it in two seconds.

Claude has the same trouble for a similar reason. A chat that has spent an hour on a page is full of reasons
for every choice on it. Ask that chat "is this good?" and it answers with those reasons in view. A fresh helper
only has the page, which is also all your customer gets.

So the checker works under a few rules:

- It sees the finished piece and what it's being checked against. It isn't told how many rounds there were or how hard
  anyone worked.
- It opens the real thing: the live page on a phone-sized screen, the video playing, the copy read aloud.
- It names the problem and hands it back. The moment a checker starts fixing, it has something to defend.

Anthropic's own guide makes a useful distinction here: passing the same task to another helper doesn't make the
answer better, but [a fresh reviewer does help](https://code.claude.com/docs/en/best-practices), because it
hasn't seen the reasoning behind the work.

## Why one named example beats "is this good?"

Ask anyone "is this good?" about a decent page and the honest answer is "yeah, pretty good." You've learned
nothing, and the page ships.

Now put it beside a page you admire and ask "which one wins, and on what?" The answer turns specific fast:
"Theirs does. It shows the finished chair before you scroll, and yours shows a paragraph."

That's something you can go and fix this afternoon.

To use it well:

1. **Pick the example before the work starts.** Choose it afterwards and you'll choose one you can beat.
2. **Make it a real thing you can open.** "Premium" and "clean" are feelings. A web address, a screenshot or a
   printed flyer is an example.
3. **Match the kind of job.** Compare a booking page with a great booking page.
4. **Ask for one gap.** A list of fifteen notes gets half done. One gap gets closed.
5. **Decide how many rounds you'll do up front.** Two is a sensible default.
6. **Borrow the thinking, leave the look.** You're asking why theirs works. You aren't copying it.

Sometimes the answer comes back "ours wins", and that's allowed. The checker still has to say what won it.

## What happens after a fail

1. The exact problem goes back to whoever made the piece.
2. They fix that problem and leave the rest alone.
3. The same check runs again on the new version.
4. If the same problem survives three tries, everyone stops and looks at the brief.

When something slips past every check and you're the one who finds it, fixing it is half the job. The other half
is adding a check that would have caught it, so you never have to find that one again. The [learning loop](LEARNING-LOOP.md) shows how to log the lesson and keep your rules from piling up.

## Guards you can switch on

Checks run when somebody remembers to run them. Guards run on their own, every time. The `guardrails` skill has
five, all switched off until you choose them:

| Guard | What it's there for |
|---|---|
| `secret-guard` | Passwords and keys ending up where they shouldn't |
| `danger-guard` | Commands that could wipe out work |
| `read-once` | Opening the same unchanged file again and again |
| `proof-guard` | Saying "done" with nothing to show for it |
| `loop-breaker` | Trying the same failing thing over and over |

The skill explains exactly what each one does before you turn it on.

## What checks can't do

- They can't tell you whether a fact is true when nobody wrote down the source. They can only tell you it has none.
- They can't predict what will sell or go viral.
- They can all miss the same thing, because the maker and the checker are both Claude. Your own eyes still count.
- They can't settle taste. If you don't like it, you don't like it, and that's a good enough reason to change it.
