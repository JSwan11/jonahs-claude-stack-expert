# Extras, one at a time

Seven optional extras. The setup parts point here at the right moment, and anyone who set up before these existed can be offered the ones they haven't seen.

The same rules as the rest of the setup apply to every one:
- Say what it is in two or three plain sentences, what it does for them, whether it costs anything and how to undo it. Then ask yes or no.
- Change nothing without a yes. Back up first, follow the settings.json rule in "How you work", test it, and log it in setup-log.md with its undo step. Add it to MY-STACK.md.
- "Skip this one" means log `SKIPPED: <extra>, <why>` and add it to "To try later" in MY-STACK.md.
- Check the docs before you name a button or a setting. If their screen shows something different, trust their screen.

## 1. Plain answers style

**What to tell them:** "This plugin comes with a reply style called plain answers. I'd answer in a few lines of everyday words: what happened, what it means and what's next. You'd get more detail only when you ask, and I'd never leave out a warning or an error. It doesn't change how I do the work, just how I talk about it."

A good fit if they said in Part 0 that they like short replies.

**Try it in one project folder:** they type `/output-style jonahs-stack-expert:plain-answers` in the terminal or VS Code. `/output-style` on its own lists every style and marks the one in use. This choice is saved for that project only.

**Every project, and the desktop app:** the desktop app has no style menu, so this is the way there. Only on a yes, add `"outputStyle": "jonahs-stack-expert:plain-answers"` to ~/.claude/settings.json. Match the letters exactly. A project's own style setting still wins over this one.

**Test:** in their next message, ask them something simple. The reply should be a few plain lines.

**Undo:** take the `outputStyle` line back out of the settings file (or restore the .bak), or pick another style from `/output-style`.

## 2. Business basics

**What to tell them:** "You can give the plugin four short answers once, so its skills and helpers don't have to ask: your business name, what you do, how you spell things (Canadian, US or UK English, say) and the tone you like. They're saved as plain text in your settings file, so put nothing private in them."

Nothing sensitive goes there: no passwords, keys, account numbers, client names or private details. If they start typing one, stop them and say why.

**How:** they type `/plugin configure jonahs-stack-expert@jonahs-claude-stack-expert` and fill in the boxes. The four settings are `business_name`, `what_you_do`, `spelling` and `tone`. Offer what to type from their Part 0 answers, in their own words, and let them change it.

**Test:** open `/plugin configure jonahs-stack-expert@jonahs-claude-stack-expert` again and check the four answers are there.

**Undo:** the same command, then clear or change the boxes.

## 3. Helpers that remember

Nothing to switch on. This one is explaining what already happens, and offering the off switch.

**What to tell them:** "Some of the Claude Stack helpers keep a short notebook for each project, in a folder called `.claude/agent-memory/` inside that project. It's things like what worked last time and how this project likes things done, so the helper gets better at your work over time. They're plain text files you can open and read whenever you like."

Then:
- It never stores passwords, keys or tokens, and nothing they wouldn't write in a normal note. If they ever spot something in there that shouldn't be, take that line out for them.
- The notes live in the project folder, so if that folder is backed up to a private GitHub copy (Part 1), the notes go along with it.
- **Turning it off:** helpers only keep notes while Claude's auto memory is on, and it's on unless someone turned it off. For every project, add `"autoMemoryEnabled": false` to ~/.claude/settings.json, on a yes. For one project only, add `"autoMemoryEnabled": false` to that project's `.claude/settings.json`, on a yes. Tell them this also turns off Claude's own memory notes, not just the helpers'.

## 4. Fewer permission pop-ups (auto mode)

**What to tell them:** "Right now I ask before most changes. Auto mode puts a safety checker in front of each step instead. Reading and editing files in your work folder goes ahead without a pop-up, and risky things still get blocked, like force pushing code, running a script straight off the internet, deploying a live site or sending your data somewhere."

Then, plainly:
- It still asks on any "ask" rule from Part 3, so sending an email still needs their yes, and it still checks with them on things like big deletions.
- If it blocks 3 things in a row, or 20 in one chat, it stops and asks them.
- The docs say straight out that it doesn't guarantee safety. Backups (Part 1) still matter.
- It needs a model that has it (Opus or Sonnet 4.6 or newer, Haiku 5.5, or Fable). If they can't find it, their model doesn't offer it or their organisation turned it off: skip it and log that.

**Try it for one chat first:** in the terminal or VS Code, Shift+Tab steps through the modes until auto shows. It's back to normal in the next chat. This is the best first step for most people.

**Make it the default:** only on a clear yes ("yes, turn it on"), set `"permissions": {"defaultMode": "auto"}` in ~/.claude/settings.json. That's the user file in their home folder, never a project's `.claude/settings.json`. Keep every other key inside "permissions" as it was. Log the undo: set it back to `"default"`.

Why Part 6 writes `"default"` in the first place: on newer versions of Claude Code, the terminal and VS Code start in auto mode when nothing is set. Writing `"default"` keeps Claude asking until they choose otherwise here. If they're not sure, the answer is no for now. They can try Shift+Tab any time.

Never switch auto mode on without that yes, and never set `bypassPermissions`.

## 5. Using it from your phone (Remote Control)

**What to tell them:** "You can start a chat on your computer and carry on from the Claude app on your phone. Your files stay on the computer, and the phone just drives. The computer has to stay on with that chat open, and while you're connected the conversation is stored on Anthropic's servers."

It needs a Pro, Max, Ultra, Team or Enterprise plan, signed in with their claude.ai account (not an API key).

**The short version:**
1. In a chat on the computer, type `/remote-control` (or `/rc`).
2. On the phone, open the Claude app, signed in to the same account. No app yet? `/mobile` shows a QR code for the app store.
3. Scan the QR code or open the link it shows (type `/remote-control` again to see them), or in the app tap Code and find the chat by name.

The full guide, with pictures of each step: https://github.com/JSwan11/jonahs-claude-stack-expert/blob/main/docs/PHONE.md

**Every chat, automatically:** only on a yes, have them turn on "Enable Remote Control for all sessions". In the terminal: `/config`, then set that option to `on`. The desktop app and VS Code have their own version of the setting; check the Remote Control docs for where it is today. Undo: set it to `off`.

## 6. Scheduled jobs: this computer or the cloud

There are two kinds, and the choice is simple.

- **On this computer (desktop):** runs only while the Claude app is open and the computer is awake. It can use files and apps on this computer. If a run was missed in the last 7 days, it does one catch-up run. Set up in the desktop app's Code tab: Scheduled, then New task, and under Advanced pick "Only on this computer".
- **In the cloud (computer off):** runs on Anthropic's computers, even with theirs switched off. Each run works on a fresh copy of the GitHub repos they pick, plus their claude.ai connectors, and can't see files on their computer. Its changes land on a separate `claude/` branch. At most once an hour. Set up at claude.ai/code/routines (New task), in the desktop app's Code tab (Scheduled, then New task), or with `/schedule` and a description. It needs a Pro, Max, Ultra, Team or Enterprise plan (on Team or Enterprise, the owner has to turn it on), and it's still a research preview.

**The one-line rule:** if the job needs files or apps on this computer, pick desktop. If it only needs GitHub and connected apps and should run with the computer off, pick cloud.

Both use their plan's usage on every run. Cloud runs start in auto mode, so remove any connector the job doesn't need, and put a "report only, never send, post or delete" line in its instructions unless they want it to act.

The weekly checkup (Part 8) reads files on this computer, so it's a desktop job.

More detail and examples: https://github.com/JSwan11/jonahs-claude-stack-expert/blob/main/docs/SCHEDULED-JOBS.md

## 7. Big jobs: workflows and deep research

One plain line is enough: "For a really big job, like research across lots of sources or checking a whole site at once, I can run a workflow, which is a team of helpers working side by side. `/deep-research` followed by your question is a ready-made one. They use a lot more of your plan than a normal chat, so save them for jobs that need them."

On a Pro plan, workflows need "Dynamic workflows" switched on in `/config` first. Only on a yes. Progress shows in `/workflows`.

The guide: https://github.com/JSwan11/jonahs-claude-stack-expert/blob/main/docs/WORKFLOWS.md
