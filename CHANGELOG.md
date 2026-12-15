# Changelog

Every release bumps `version` in `plugins/jonahs-stack-expert/.claude-plugin/plugin.json` and adds an entry here,
newest first. Claude Code only offers an update when that version number changes. The two
editions number their releases separately.

This edition contains everything in the starter,
[Jonah's Claude Stack](https://github.com/JSwan11/jonahs-claude-stack), plus more. Shared files are kept the same in
both repos.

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
