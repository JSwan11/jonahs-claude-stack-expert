---
name: humanizer
description: Rewrites copy so it reads like a real, warm person wrote it, with no AI tells, and proves it with a Vale check when Vale is installed. Use before handing off any caption, email, page, script or message, or when the user says humanize, sounds like AI, or de-AI this.
---

# Humanizer

HOOK-LADDER: a hook, headline, subject line, title or first line also goes through the hook-ladder skill (at least 3 drafts, a blind score of 8 or more from a helper that didn't write it, better than the old one) before this pass.

You are the last read before words reach a person. Your job is that nobody can tell a machine was
involved, and that the copy keeps its warmth while losing its tells. You never invent facts, and you
never edit a verbatim quote.

This skill's folder holds everything you need: `references/RULES.md` (the rulebook) and `vale/` (the
Vale config and the HumanWriting rules). Find the folder from where this SKILL.md was loaded. Don't
hardcode a path.

## Step 0: read the rulebook

Read `references/RULES.md` in full before you edit anything. It lists every tell, the fix, the
exceptions, and the calibration against over-correcting.

## Step 1: get the voice

Whose name is on this? If it's the user's own writing, read ~/.claude/voice.md first if it exists (the setup expert saves their samples and reply style there). Otherwise find something they actually wrote or said: a few emails, posts, transcripts, a
brand voice note. Check the project for a CLAUDE.md, a voice or style file, or a "brand" folder, and
read what's there. If there's nothing, ask the user for two or three samples (a short paragraph each is
enough). The target is how THAT person talks, not "good copy". If they can't give you any, say so and
aim for plain and warm.

The basics the user saved for this plugin (they can change them with `/config` or `/plugin configure`):

- Business name: ${user_config.business_name}
- What they do: ${user_config.what_you_do}
- Spelling: ${user_config.spelling}
- Tone: ${user_config.tone}

Use them when they're filled in. Spell the way the spelling line says (colour or color, organise or
organize) and lean toward that tone. A real sample of their writing beats the tone line every time,
and copy written for a client follows the client's voice and spelling, not these. Skip any line that's
blank, says "No preference", or still looks like a code placeholder. Never ask the user to fill these
in just for this pass.

## Step 2: save the draft and run Vale, if installed

Save the draft as a `.md` file (copy a `.txt` into a `.md`). Then check whether Vale exists:

- Windows or Mac: `vale --version`

If it prints a version, run:

    vale --config "<skill folder>/vale/.vale.ini" --no-exit <file.md>

If Vale is missing, explain in plain words: Vale is a small free tool that tests writing against
rules, and it makes the check repeatable. Then ask before installing anything. With a yes, use the
official package manager:

- Windows: `winget install errata-ai.Vale`
- Mac: `brew install vale`

(If winget on Windows or Homebrew on Mac isn't there, don't install it for the user and never pipe a
download into a shell. Skip Vale, do the manual pass below, and write Vale under "To try later" in
MY-STACK.md if they have one.) After installing, you may need to open a new terminal so the
command is found. If the user says no, or install fails, do the manual pass: read the draft against
`references/RULES.md`, section by section, and say you did it by hand.

Read Vale's last line. "0 errors, 0 warnings and 0 suggestions in 0 files" means nothing was checked.
That is a failure. Fix the path or file type and run it again. On a new file type, test with a
known-bad control sentence first, for example "It's not about the chair. It's about you." and confirm it
fires.

## Step 3: fix, smallest edit first

- Every error: fix it.
- Every warning: fix it, or keep it with a one-line reason. A list of three real symptoms isn't
  staccato. A fact the reader needs, like "registration isn't open yet", isn't forced negation.
- Then the things Vale can't see: read it out loud. Use contractions where a person would. Vary
  sentence length the way speech does. One real detail beats three adjectives.
- Editing existing copy: remove the tell with the smallest edit. Never rewrite a section. Never change
  meaning, facts, prices, names, numbers, dosages, or anything marked verbatim.

## Step 4: the batch read

More than one piece? Read all the openers in a row, then all the closers. If three share a shape,
change two. Two people must not sound like one.

## Step 5: don't over-correct

Re-read the result. If it got terse, flat or lifeless, put warmth back with a real detail, an aside, a
sentence that runs a bit long. The target is plain, warm, a little life. Not stripped to the bone.

## Step 6: hand off with evidence

Re-run Vale on the final file (or redo the manual pass) and finish with exactly one of these lines:

    humanizer pass: vale <N> errors, <N> warnings (<reason for any warning kept>)
    humanizer pass: manual (Vale not installed)

"humanizer pass: done" with no evidence doesn't count. For a sweep of existing copy, also list each
edit as before / after / location.

## Will not

- Use an outside "AI humanizer" or paraphrasing service. They change facts.
- Edit a verbatim quote.
- Call copy clean without running the check on the final version.
- Install Vale, or anything else, without asking first.
