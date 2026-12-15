# How the setup learns from mistakes

This is the short version that ships with the plugin. The wrap-up skill and the weekly checkup both follow it.

The idea in one line: **every mistake that got through becomes a rule or a test, and every rule gets checked
later to see if it earned its place.**

## The loop

1. **Catch it.** At the end of a job, `/wrap-up` asks two things: did the person correct Claude, and did a slip get
   through that a check should have caught?
2. **Write it down.** With a yes, wrap-up adds one entry to the project's `CORRECTIONS.md` (newest at the top):

   ```
   ### 2026-03-09
   Went wrong: the page promised same-day quotes, but the shop only does that Monday to Wednesday.
   Now stops it: CLAUDE.md rule "Every timing promise is checked against the opening hours page." (trial until 2026-04-09)
   ```

   An entry isn't finished until the last line names the rule or test that now stops it.
3. **Make the rule.** The rule itself goes in the right `CLAUDE.md`, one line: the project's for project lessons, or
   the account-wide `~/.claude/CLAUDE.md` for lessons that hold everywhere. New rules end with `(trial until <date a
   month out>)`. If a script or checker can catch the mistake every time, add that instead, because a test beats a
   rule.
4. **Review it.** The weekly checkup lists every rule whose trial date has passed. For each one, the person decides:
   - **Keep** it: drop the trial note. It caught something, or clearly stops a real risk.
   - **Retire** it: it never fired, or it slowed work down for nothing. Move the line to `CORRECTIONS.md` under
     `## Retired`, with the date and the reason, so it can come back if the mistake does.
5. **Spot repeats.** If the same kind of mistake shows up three times in `CORRECTIONS.md`, the rule isn't working.
   Change it, or turn it into a test.

## Where each thing lives

| File | What it holds | Loads into every chat? |
|---|---|---|
| `~/.claude/CLAUDE.md` | Account-wide rules, including lessons that hold everywhere | Yes |
| `<project>/CLAUDE.md` | That project's rules and lessons | Yes, in that project |
| `<project>/PROGRESS.md` | Where the work stands, newest entry on top | The top entry only |
| `<project>/CORRECTIONS.md` | The history: what went wrong, what now stops it, what got retired | No, it's read when needed |

Keep CLAUDE.md files short. They load into every chat, so a pile of old rules costs you on every message.
