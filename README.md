# Jonah's Claude Stack: Expert Edition

This is a way to run a small business with Claude: a team of specialists with written methods, a line of
checks every job has to pass, and notes that carry from one chat to the next. You can read it, borrow
from it, or install the whole thing.

| | |
|---|---|
| **72 expert helpers** | Art director, copywriter, fact checker, offer architect, video editor and 67 more. Each one has its own methods, a definition of done, and a list of what it won't do. |
| **24 skills** | Design rules, a human-writing checker, a hook scorer, a guided setup, and seven business and marketing experts. |
| **A panel of seven experts** | Playbooks built from the public work of Hormozi, Schwartz, Brunson, MrBeast, Weiss, Gerber and McNeill, with a method for settling it when they disagree. |
| **5 safety guards** | Small programs that stop common mistakes, like saving a password online or saying "done" with no proof. They're off until you turn them on. |
| **327 tools, posts and ideas, judged** | What I use, what's worth trying, what I passed on and why. |

Made by Jonah at [builtbyjonah.ca](https://builtbyjonah.ca).

## Start here

Short on time? Read these three:

1. **[One job, start to finish](docs/example-job/01-request.md)**. A made-up furniture repair shop asks for a page. Watch the brief, the first draft, the expert pass, the checks that send it back, and the final copy.
2. **[How a job runs](docs/HOW-A-JOB-RUNS.md)**. The same path, explained.
3. **[The quality checks](docs/QUALITY-CHECKS.md)**. What each one catches and who runs it.

Then open a helper. Try [the Canadian accountant](plugins/jonahs-stack-expert/agents/small-business-accountant-canada.md), [the texting rules checker](plugins/jonahs-stack-expert/agents/sms-compliance-specialist.md) or [the Google Sheets script writer](plugins/jonahs-stack-expert/agents/google-apps-script-engineer.md).

## Why the work comes out good

```mermaid
flowchart LR
    A[Your request] --> B[Brief<br/>who it's for, the goal,<br/>the facts, the example to beat]
    B --> C[The right helper<br/>makes it]
    C --> D[Expert pass<br/>on the finished draft]
    D --> E{Checks by helpers<br/>who didn't make it}
    E -- gap found --> C
    E -- passes --> F[You say yes]
    F --> G[Notes saved<br/>for the next chat]
```

- **The maker never grades their own work.** A separate helper opens the real page, file or video and checks it.
- **"Is this good?" is the wrong question.** Claude will nearly always say yes. The critic gets one strong example and has to say which one wins, and the single biggest reason.
- **Facts get traced.** Every claim goes back to where it came from, or it comes out.
- **Writing gets checked by a program as well as a person.** It flags the habits that make copy sound like AI.
- **A person has the last word.** Nothing gets sent, posted, bought or deleted without a yes.

## What's inside

**The helpers.** The full list, by kind of work, is in [SEATS.md](plugins/jonahs-stack-expert/skills/setup-expert/references/SEATS.md).

| Area | A few of them |
|---|---|
| Running the work | team-lead, reality-checker, gauntlet-critic, fact-checker, build-scoping-estimator, delivery-time-auditor |
| Brand, offers and sales | brand-strategist, offer-architect, funnel-architect, sales-conversion-specialist, growth-lead, launch-strategist |
| Websites and design | art-director, ux-ui-designer, web-developer, motion-designer, information-designer, print-production-specialist |
| Words | conversion-copywriter, hook-copywriter, email-marketing-specialist, sms-compliance-specialist |
| Video and social | short-form-video-editor, retention-strategist, video-frame-designer, podcast-repurposing-specialist, trend-researcher |
| AI for a business | ai-stack-architect, automation-analyst, ai-walkthrough-designer, ai-efficiency-engineer |
| Money and operations | financial-model-reviewer, small-business-accountant-canada, operations-analyst, sop-architect |

**The expert panel.** Ask `/expert-panel` about a price, an offer, a hire or a launch. It picks the two to four
experts whose work fits, gives you each one's take, shows where they clash, and ends with one recommendation.
They're built from talks, videos, interviews and outside summaries. The books weren't read, and each playbook says where
it's thin. None of these people are connected to this project.

**The safety guards.** Ask `/guardrails` to walk you through them. It explains each guard, backs up your settings,
and turns on only the ones you pick. They catch mistakes; they aren't a security system. The limits are written down in
[GUARDS.md](plugins/jonahs-stack-expert/skills/guardrails/references/GUARDS.md).

**A few extras.** All of them are optional, and `/setup-expert` offers each one and asks first.

- **An expert review in one go.** `/jonahs-stack-expert:expert-review` with a file or some pasted text runs up to five
  checkers at once (facts, plain words, will it work, fresh eyes, and layout for visual pieces), then hands you one
  ranked fix list. It looks and changes nothing. Running many helpers at once uses more of your plan.
- **Plain answers.** An answer style you can switch on: a few lines in everyday words, more detail only when you ask.
- **Your business basics.** Four short, optional questions (business name, what you do, spelling, tone) that the
  writing check and the team lead use. Nothing sensitive goes there.
- **Helpers that remember.** 23 helpers keep short notes about your project between chats, in `.claude/agent-memory/`.
  They're told never to store passwords, keys or client secrets.

**The guides.**

- [How a job runs](docs/HOW-A-JOB-RUNS.md) and [the quality checks](docs/QUALITY-CHECKS.md)
- [House rules](docs/HOUSE-RULES.md): ten evidence rules for checking work, which you can paste into your own `CLAUDE.md`. Each helper also carries a short list of everyday habits at the end of its file
- [The learning loop](docs/LEARNING-LOOP.md): turn each missed mistake into a test or a rule, and retire rules that stop earning their place
- [Scheduled jobs](docs/SCHEDULED-JOBS.md): a daily health check and five other look-only background jobs, with Windows, Mac and desktop app setup, plus cloud jobs that run with your computer off
- [Tool scouting](docs/TOOL-SCOUTING.md): how to keep an inbox of saved links and decide on each one quickly
- [When to use many helpers](docs/WORKFLOWS.md): the shapes of work that justify a crowd, the ones that don't, and how to run a big job across many helpers at once
- [Spending wisely](docs/SPENDING-WISELY.md): strong work without burning through your plan, including how hard each helper thinks and which ones keep notes
- [Using it from your phone](docs/PHONE.md): carry on a chat from the Claude app while your computer does the work
- [Fewer permission pop-ups](docs/PERMISSIONS.md): what auto mode does, what it still stops, and how to turn it on if you want it
- [Testing the skills](docs/EVALS.md): a small test suite that checks key skills load when they should and do their job, compared with no plugin
- [How the reels get made](docs/REELS.md): the whole process, explained. The code isn't included.
- [Six procedures](docs/procedures/) you can copy, and [a blank one](docs/procedures/TEMPLATE.md) to fill in

**The stack list.** Every AI tool and idea I've looked at, with the decision and the reason:
[in use and worth trying](plugins/jonahs-stack-expert/skills/setup-expert/references/STACK.md), and
[passed on](plugins/jonahs-stack-expert/skills/setup-expert/references/STACK-SKIPPED.md). To keep one of your own, see
[tool scouting](docs/TOOL-SCOUTING.md).

**Notes that carry over, and a loop that learns.** Claude starts every chat with a blank memory, so the stack keeps four
plain files for it:

| File | What it holds | When Claude reads it |
|---|---|---|
| `~/.claude/CLAUDE.md` | Your account-wide rules | Every chat |
| `<project>/CLAUDE.md` | That project's rules, on top of yours | Every chat in that project |
| `<project>/PROGRESS.md` | Where the work stands, newest entry on top | The top entry, at the start of each chat |
| `<project>/CORRECTIONS.md` | Every mistake that got through, and the rule or test that now stops it | When it's needed |

`/wrap-up` writes the next `PROGRESS.md` entry and proves it's saved. When you correct Claude or a slip gets through, it
offers to log it and add a one-line rule on a one-month trial. The weekly checkup lists rules whose trial has ended, and
you keep or retire each one. The short version ships with the plugin as
[LEARNING.md](plugins/jonahs-stack-expert/skills/wrap-up/references/LEARNING.md); the long one is
[the learning loop](docs/LEARNING-LOOP.md).

## Install it

You can read everything here without installing a thing. To use it, you need the
[Claude desktop app](https://claude.com/download) on a paid plan. On Windows, the notes that carry between chats also
need Git for Windows (free), which the setup offers to install with your yes. The optional safety guards need
Python 3.8 or newer, and `/guardrails` tells you if it's missing. Version 1.2.0 needs Claude Code 2.1.271 or newer.

1. Open the Claude app, click **Code**, and open a new folder for your Claude work.
2. Paste this and press Enter:

```txt
Read https://raw.githubusercontent.com/JSwan11/jonahs-claude-stack-expert/main/SETUP.md and follow it.
```

Claude walks you through the rest and asks before every change. If that link won't open for some reason, this paste
does the same job through GitHub's own tool:

```txt
Read SETUP.md from the GitHub repo JSwan11/jonahs-claude-stack-expert and follow it. If you need the GitHub CLI for that, help me sign in (I'll run gh auth login --web myself in a terminal, then gh auth setup-git), and ask before you install anything.
```

You sign in on GitHub's own page, never in the chat.

**Comfortable with a terminal?** Run:

```bash
claude plugin marketplace add JSwan11/jonahs-claude-stack-expert
claude plugin install jonahs-stack-expert@jonahs-claude-stack-expert
```

Then start a new chat and type `/setup-expert Build my Claude setup. Start with Part 0.`

**Already have my starter edition?** This edition includes everything in it, plus the extra helpers, the expert
panel, the guards and the guides. Install one or the other, never both, or you'll get two copies of every helper. If
you have the starter, uninstall it first (`/plugin`, or `claude plugin uninstall jonahs-stack@jonahs-claude-stack` in
a terminal). Your project folders and notes stay as they are.

## Good to know

- Claude loads a one-line description of each helper until you use it. The work itself is what uses up your plan, and most helpers run on one of Claude's stronger models. On a smaller plan, save the big jobs for when they matter.
- It never asks for passwords or keys, and unwanted files get moved to a folder called `_old`, never deleted.
- Every business and person in the examples is made up. There's no client work in this repo.
- The years of experience in each helper are a role for Claude to play. The named methods and checks do the work.
- Found a problem or have an idea? Open an issue on [this repo's Issues page](https://github.com/JSwan11/jonahs-claude-stack-expert/issues).
- To update, ask Claude to "update the jonahs-stack-expert plugin", then start a new chat. The [changelog](CHANGELOG.md) says what changed in each version.

## Credits and licence

My own parts are under the [MIT License](LICENSE). Six design skills come from other people's open projects and keep
their own licences in their folders: platform-design-skills (MIT, three skills), Kyle Zantos's design-motion-principles
(MIT), Vercel's web-interface-guidelines (MIT) and Paul Bakaus's Impeccable (Apache 2.0). The writing check runs on
[Vale](https://vale.sh) by errata-ai (MIT).
