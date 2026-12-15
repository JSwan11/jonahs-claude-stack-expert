# House rules

Ten rules about evidence, plus a few habits. They're short on purpose. Each one stops a mistake that looks
fine when it happens and costs you later: a number nobody counted, a check that passed because it never ran,
a "done" nobody opened.

The helpers' own files carry a shorter list of everyday habits (under "House rules" at the end of each one), and the
checking helpers apply these ten. You can paste them into your own `CLAUDE.md` so your plain chats do
too. The examples use Harbour & Pine, a made-up furniture repair shop run by Dana.

## The ten rules

### 1. Read a file to its end before you rely on it

A file that got cut off halfway is an unread file. If a read comes back short, keep paging. For a very long
file, read its index and search it for your terms, and say that's what you did. An audit, a count or a rewrite
needs the whole thing.

*Example.* Claude says Dana's price list has no entry for table legs. It only read the first 200 lines, and the
legs are on line 340. The claim was wrong, and so was the quote built on it.

### 2. Tell original sources from summaries

The original is the file, the page, the receipt or the recording. A summary is somebody's account of it: a chat
recap, a note, a report from a helper. Summaries drift. Say which one you're looking at, and open the original
before you state anything that matters.

*Example.* A helper's report says "the booking form was fixed." The report is a summary. The form on the live page
is the original, and it still sends nothing.

### 3. Count a list at its source, and never repeat someone else's number

If a number matters, count it yourself where it lives. A number in a note, a README or a previous reply is a
claim, and it goes stale the day something is added.

*Example.* The notes say "72 helpers." Listing the folder gives 71. The count that goes in the proposal is the
one from the folder.

### 4. A "doesn't exist" claim needs a second, different search

One search that finds nothing only proves that search found nothing. Try again a different way: another spelling,
another folder, another tool. Only then say it isn't there, and say what you tried.

*Example.* A search for "invoice template" comes up empty. Searching for the file type `.docx` in the same folder
finds `Quote-and-Invoice.docx`.

### 5. Test a checker on a known-bad sample before you trust it

A checker that has never failed might not be able to. Feed it something you know is wrong and see it say so. Then
run it on the real thing.

*Example.* Before trusting a link checker on Dana's site, you point it at a page with one deliberately broken
link. It reports zero problems. The checker is broken, and the clean result on the real site meant nothing.

### 6. A file a checker couldn't read is UNCHECKED, never CLEAN

"No problems found" and "couldn't look" are different answers, and they must never share a label. A locked
file, a missing permission, a skipped folder or a crash all mean unchecked.

*Example.* A scan of forty photos reports "no issues." Six are in a format it can't open. The honest report is
"34 clean, 6 unchecked."

### 7. Never quietly fall back to a worse substitute. Say so.

When the real thing fails, swapping in something weaker without a word is how bad work gets passed off as good.
If you can't do it the intended way, say what you did instead and what it costs.

*Example.* The live page won't load, so Claude reviews the saved copy from last week and reports "looks good."
What it should say is "I couldn't load the live page. This is the saved copy from last week."

### 8. Write the done-test before you build

Decide how you'll know the job worked before you start. A test written afterwards tends to fit what got built.
"Make the page good" can't fail. "A stranger can say what the shop fixes and how to get a price within ten
seconds on a phone" can.

### 9. Stop and ask after three failed fixes

Two failed tries is a pattern, and three is a sign that the plan is wrong, not the effort. Stop, say what you
tried and what happened each time, and ask. Trying a fourth variation of the same idea only adds to the pile.

*Example.* Three different fixes for a form that won't send all fail. The fourth message should be "here's what
I've tried and what I think is really going on," not another guess.

### 10. Done means checked on the real output

Open the saved file, the rendered page, the playing video or the test run, and look. "I made the change" is a
report about effort. "I opened the page on a phone-sized screen and the button is where it should be" is a
report about the result.

## Habits

Smaller things that keep the setup pleasant to live with.

- **Quiet updates.** Work without a running commentary. Ping the person only when they're needed: a decision that's
  theirs, a block you can't get past, a permission, or a finished job.
- **Plain session names.** Name each chat for its project and job in a few words, such as "Harbour & Pine: repair
  page rewrite". You'll thank yourself when there are twenty in the list.
- **Stop only the servers you started, by their process id.** A server or background program you launched gets
  stopped before you hand back. Stop it by its id, never by name (`kill 4312`, not `pkill node`), because
  stopping by name also closes the ones your other chats are using.
- **Syncing across computers.** If your work lives on more than one machine, pull before your first edit, push when
  you close, and add files by name, never with `git add -A` or a whole folder, so a stray file doesn't ride along.
- **Resume a helper that ran out of turns.** If a helper stops partway because it hit its turn limit, continue the
  same helper with a message ("carry on from where you stopped"). Starting a new one throws away everything the
  first one had already read.

## Why these are written down

Each rule came from watching a confident answer turn out to be wrong. The remedies are cheap, a second search or a
quick count, and the mistakes are expensive. The [learning loop](LEARNING-LOOP.md) explains how to add your own
rules when something slips past, and how to retire the ones that stop earning their place.
