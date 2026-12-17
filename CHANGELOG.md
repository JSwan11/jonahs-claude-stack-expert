# Changelog

Every release bumps `version` in `plugins/jonahs-stack-expert/.claude-plugin/plugin.json` and adds an entry here,
newest first. Claude Code only offers an update when that version number changes. The two
editions number their releases separately.

This edition contains everything in the starter edition, plus more. Shared files are kept the same in both.

## 1.2.0 (2026-12-17)
Nine newer Claude Code features, each checked against Claude Code's own docs first. Needs Claude Code 2.1.271 or newer.
- Every helper now has an effort level matched to how hard its work is, next to its model. The rule is in
  `docs/SPENDING-WISELY.md`.
- 23 helpers keep short project notes between chats (`memory`), each told what to keep and never to store passwords,
  keys or client secrets. The blind critics and the look-only setup checker stay without memory on purpose.
- New workflow, `/jonahs-stack-expert:expert-review`: up to five checkers at once on a finished piece, then one ranked
  fix list. `docs/WORKFLOWS.md` covers workflows and the built-in `/deep-research`, and that they use more of the plan.
- New output style, `jonahs-stack-expert:plain-answers`.
- Four optional setup questions (business name, what you do, spelling, tone), used by the writing check and the team
  lead. Nothing sensitive.
- A plugin eval suite (8 cases, `plugins/jonahs-stack-expert/evals/`) and `docs/EVALS.md` on how to run it.
- New guides: `docs/PHONE.md` (Remote Control) and `docs/PERMISSIONS.md` (auto mode). `docs/SCHEDULED-JOBS.md` adds
  cloud jobs that run with the computer off, and when to pick cloud or desktop.
- `/setup-expert` offers each of these as an opt-in extra and asks before changing anything. It never turns on auto
  mode without a yes.
- New tests for the helper settings, the setup questions and the workflow.

## 1.1.1 (2026-12-15)
- One helper step reads more plainly.

## 1.1.0 (2026-12-15)
- The learning loop now ships with the plugin: `wrap-up/references/LEARNING.md`, `/wrap-up` offers to log each
  lesson, and the weekly checkup lists rules whose trial has ended. `docs/LEARNING-LOOP.md` stays the long guide.
- README: how the stack remembers and learns, which edition to pick, and how to install while the repo is private.
- Version numbers and this changelog.
- The team-lead helper no longer points at a repo-only file it can't open once installed.
- Example job: placeholder drive paths replaced with plain relative ones.
- The PROGRESS template uses "Waiting on you", the label the scheduled jobs look for.
- Guard notes link to the quality-checks guide on GitHub, so the link works once installed.
- House rules: the README and the guide now say which list the helpers carry and which ten rules the checkers apply.
- The learning loop uses one file (`CORRECTIONS.md`) and says how the weekly checkup and the monthly pass fit together.

## 1.0.0 (2026-12-14)
- First release: 72 expert helpers, 24 skills, seven expert playbooks, opt-in safety guards and the guides.
