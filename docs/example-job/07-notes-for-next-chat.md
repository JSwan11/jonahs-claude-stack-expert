# 7. Notes for the next chat

> **Harbour & Pine, Dana and her customers are invented.** The checks are real. The helpers ran on these files, and
> their answers are pasted in as they came back.

The words are approved, so this job's finished. Building the page is a different job and gets its own chat. `/wrap-up`
writes this entry at the top of the project's `PROGRESS.md`:

```text
### <today's date> Chair repair page: words approved
- Done: final copy for the "Bring It Back to Life" page, approved by Dana.
  It's in copy/chair-repair-final.md. Headline scored 9/10 blind, fact check
  cleared after one fix, writing check clean.
- Not done: it lost the blind comparison to the named bar three rounds running.
  Last gap: the first screen is slower than the bar's. Dana kept her headline
  and approved anyway. Layout and build aren't started. Nothing is live yet.
- Waiting on you: do you want to offer a guarantee? The page works without one.
NEXT STEP: plan the phone layout for the page from the approved copy.
NEXT PROMPT: Read copy/chair-repair-final.md and briefs/chair-repair.md, then have
the ux-ui-designer plan the phone layout for the chair repair page. Keep the words
exactly as they are. Try a shorter first screen and compare it blind with the bar.
```

Then it runs the save check. When that says `SAFE TO /clear`, Dana clears the chat.

## Why each line is there

- **Done** names the file, so nobody has to go looking for the right version.
- **Not done** says plainly that the page lost to the bar and that nothing's live. "Chair page done" would've been easy
  to misread next week.
- **Waiting on you** holds the things only Dana can decide. They don't block the next step, and it says so.
- **NEXT STEP** is one thing.
- **NEXT PROMPT** works in an empty chat. It names the files, the helper and the one thing not to change.

## What happens next

Dana opens a new chat in the same folder a few days later. The plugin loads that entry by itself. She pastes the next
prompt, and the `ux-ui-designer` starts on the layout with the approved words in hand. She doesn't explain the chair page
again.

From there it follows [the new web page procedure](../procedures/new-web-page.md) from step 3, skipping steps 5 and 6
because the words are approved. Step 9 is the blind comparison again, this time with a real layout.

[Back: the final copy](06-final-copy.md) · [Start again: the request](01-request.md)
