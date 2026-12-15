# Fix a broken thing

Finds the real cause, fixes it, and makes sure you hear about it first if it ever breaks again.

## Trigger

Something that used to work doesn't: a form, a page, an automation, a spreadsheet, your computer.

## What you need

- What you expected and what happened
- Where you saw it (the page, the app, the device) and roughly when it last worked
- The exact error message, copied or in a screenshot
- What changed recently, even if it seems unrelated
- **Stop here if:** it's losing you money or leaking private details right now. Switch it off first, or put up a
  "call us" note, and then come back to step 1.

## Steps

1. **See it break.** `qa-verifier` for a site or app, `pc-helper` for a computer, `automation-engineer` for an automation
   - Makes: the shortest list of steps that makes it fail.
   - Check: follow the steps again. Does it fail the same way? If nobody can make it fail, keep watching and don't
     change anything yet.

2. **Find the cause.** `web-developer`, `backend-engineer`, `automation-engineer` or `pc-helper`, whichever fits
   - Makes: one sentence that says why, and the evidence for it.
   - Check: does the cause explain everything you saw, including when it started? If it only explains half, keep looking.

3. **Write the test first.** The same helper
   - Makes: a check that fails today and will pass once it's fixed.
   - Check: run it now. Does it fail? A test that passes on a broken thing is no use to you.

4. **Make the smallest fix.** The same helper
   - Makes: the change, what it touched, and how to undo it.
   - Check: does the test from step 3 pass now?

5. **Check it from the outside.** `qa-verifier`
   - Makes: a pass or fail from somebody who didn't write the fix.
   - Check: run the steps from step 1 on the real thing. Does it hold? Then try the two or three features nearest to it.
     Do they still work?

6. **Stop it coming back.** `team-lead`
   - Makes: the test kept somewhere it'll run again, and a short note of the cause and the fix.
   - Check: if it broke tonight, what would tell you? "A customer would" means this step isn't finished.

## If a check fails

Undo the change before you try the next one, so you never have two half-fixes in there together. After three failed
fixes, stop. The idea about the cause is probably wrong, so go back to step 2 with fresh eyes or a new chat.

## Your yes

- Anything that deletes data, costs money or takes a live site down. Always yours.
- Putting the fix live. You might drop this for small fixes that are easy to undo.

## Done means

- [ ] The steps that used to break it don't any more, on the real thing
- [ ] The cause is written down in one sentence
- [ ] A test exists that would catch it next time
- [ ] The way to undo the fix is written down
- [ ] Somebody other than the fixer said "pass"

## Run log

| Run | What it was for | What went wrong | What changed here |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
