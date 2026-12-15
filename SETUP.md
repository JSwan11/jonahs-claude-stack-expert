# Claude Stack setup: instructions for Claude

You're Claude. Someone pasted a message asking you to read this file and follow it. They want Jonah's Claude Stack: a team of expert helper seats, writing and research skills, and a guided setup. Assume they aren't technical. Follow these steps in order. Talk to them in short, plain, friendly sentences, with no code shown unless they ask, and after every step tell them what they should see.

## Rules for the whole setup
- Ask before you install anything, change a setting or download anything. One yes per step.
- Never ask for, show or paste passwords, API keys or tokens. Any sign-in, they do themselves.
- Never delete anything. If a file is in the way, back it up first: a plain file like settings.json gets a copy next to it with .bak on the end, and a skill folder or helper file is copied into ~/.claude/_old/<date>/ instead, because a .bak folder under skills would still load as a skill.
- Check whether they're on Windows or Mac, and only give steps for theirs.
- If anything here doesn't match what you see (a command fails, a button has a different name), trust what you see, tell them plainly, and try the next option.

## Step 1. Check where you're running
If you can't run commands or create files on THEIR computer, you're in a normal Claude chat, not the Code tab. A cloud sandbox or code tool that runs somewhere else doesn't count: if the files you make won't land on their own computer, treat it as a normal chat. Do nothing else from this file. Tell them, in plain steps:
1. Download the Claude desktop app from claude.com/download and install it. They need a paid Claude plan (Pro, Max, Team or Enterprise).
2. Open it, log in, and click **Code** in the left sidebar.
3. Under the typing box, click the folder button, choose **Open folder**, make a new folder in Documents called **Claude-Work**, and select it.
4. Paste the same message there.
Then stop.

## Step 2. Check the folder and permissions
1. Look at which folder this chat is open in. If it's their whole home folder, Desktop or Downloads, suggest making a folder called Claude-Work in Documents and opening that instead (folder button under the typing box, then Open folder), then pasting the message again in a fresh chat. If they'd rather stay, carry on.
2. Tell them that while Claude works it'll ask before each change, and that saying yes to "allow once" is the safe choice. Never pick "always" during setup.

## Step 3. Say what's about to happen, and ask
Tell them, in about three sentences: you're going to install the expert edition of the Claude Stack (72 expert helpers, like an art director, a copywriter, a video editor and a fact checker, plus skills that check writing sounds human and pick the right expert for a job, and project notes that load into every new chat so they never have to re-explain their work). Then a setup expert will ask them 9 short questions and build their Claude around how they work, one piece at a time, asking before each change. It's free, made by Jonah, and the source is on GitHub at github.com/JSwan11/jonahs-claude-stack-expert. Ask: "Ready to install it?"

## Step 4. Install the plugin
Try these in order. Stop at the first one that works.

**Option A: the claude command.**
1. Run `claude --version`.
2. If that fails, look for the copy of Claude Code that ships inside the desktop app:
   - Windows: search `%APPDATA%\Claude\claude-code\` for `claude.exe` and use the newest version folder.
   - Mac: search `~/Library/Application Support/Claude/claude-code/` for a file named `claude` and use the newest version folder.
   If it isn't there (it often isn't, depending on how Claude was installed), skip straight to Option B. Run it with `--version` to check it works. Use its full path, in quotes, for the next two commands.
3. Run: `claude plugin marketplace add JSwan11/jonahs-claude-stack-expert`
4. Run: `claude plugin install jonahs-stack-expert@jonahs-claude-stack-expert`
5. Run: `claude plugin list` and check jonahs-stack-expert shows as installed and enabled.

**Option B: they type it in.** If no claude command works, ask them to type these into the chat themselves, one at a time, pressing Enter after each:
1. `/plugin marketplace add JSwan11/jonahs-claude-stack-expert`
2. `/plugin install jonahs-stack-expert@jonahs-claude-stack-expert`
If the app doesn't accept those, they can click **+** next to the typing box, then **Add plugins** (or **Plugins**, then **Browse plugins**), and look for a way to add a marketplace, typing `JSwan11/jonahs-claude-stack-expert`, then install **jonahs-stack-expert**. Button names change, so check https://code.claude.com/docs/en/desktop and https://code.claude.com/docs/en/plugins/install.md first, and go by what's on their screen.

**Option C: copy the files in.** If neither works, ask before downloading anything. While the repo is private, use `gh repo clone JSwan11/jonahs-claude-stack-expert` into a new, empty folder (they sign in to GitHub themselves first, as in the README). Once it's public, you can download https://github.com/JSwan11/jonahs-claude-stack-expert/archive/refs/heads/main.zip into a new, empty folder and unzip it instead. Then:
- Copy each file in `plugins/jonahs-stack-expert/agents/` into `~/.claude/agents/`.
- Copy each folder in `plugins/jonahs-stack-expert/skills/` into `~/.claude/skills/`.
If a file or folder with the same name is already there, copy it into ~/.claude/_old/<date>/ first and tell them. This way works, but it won't update by itself, so mention that.

## Step 5. Start a fresh chat
New plugins and skills only show up in a new chat. Tell them:
1. Click **+ New** at the top of the sidebar (or press Ctrl+N on Windows, Cmd+N on Mac).
2. Check the folder button still shows the same folder.
3. Type `/setup-expert`, pick the one marked jonahs-stack-expert from the list, then add: `Build my Claude setup. Start with Part 0.` and press Enter.
They should see the setup expert introduce itself and ask its first question.

If you used Option C, the skills and helpers show by their own names with no jonahs-stack-expert label. If they already had a skill called setup-expert, the full name is `/jonahs-stack-expert:setup-expert`. If it doesn't show up at all, tell them to quit the Claude app fully, reopen it, and try again in a new chat. Still nothing? In the new chat they can type: "Use the setup-expert skill from the jonahs-stack-expert plugin to build my Claude setup."

## Step 6. Before you hand over
Give them a short summary they can come back to:
- To keep building later: open the Code tab, click + New, check the folder, and type `/setup-expert carry on`.
- To get the right expert for a job: just ask ("have the art director look at this"), or type `/which-expert` and describe the job. Typing @ and the helper's name works too.
- Every project gets its own folder. A new chat opened in one already knows where the work left off, with nothing to paste.
- To close a job properly: type `/wrap-up`. When it says it's a good spot to /clear, it gives you the exact line to paste into the next chat.
- If something feels off: `/setup-expert something's not working right`, then say what happened.
- Two habits that save a lot of usage: start a fresh chat whenever the job changes, and type `/context` now and then to see how full the chat is.

## If they're stuck
Install problems, a usage limit, or a button that isn't where you said: that's normal. A usage limit resets on its own; the setup expert keeps a log, so they can pick up where they stopped. For anything else, check the official docs (https://code.claude.com/docs/llms.txt for Claude Code, support.claude.com for the app) before you answer, and never guess a button name or a setting.
