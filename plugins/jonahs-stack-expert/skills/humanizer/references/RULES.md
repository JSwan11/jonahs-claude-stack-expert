# Human writing rules

The one rulebook the humanizer skill works from. It covers what to remove, what to put back, the
exceptions, the calibration, and how to check.

Scope: anything a person reads. Captions, scripts, hooks, slides, emails, DMs, landing pages,
proposals, slide sets, bios, UI text, and your own chat replies. Not bound: code, file paths, quoted
source text, and verbatim quotes from other people (never edit a quote).

## 1. The test that outranks every rule

Read it out loud. Would the person whose name is on it really say that, to one real person, in that
way? If not, rewrite it. Good writing doesn't make the reader notice it was written.

Calibration (the part people drop): "humanize" means sound like a real, warm human. It does NOT mean
strip the copy to the bone. An over-corrected pass kills the tells and leaves the text terse, flat and
bland. Aim for the middle: plain, concrete, owner-operator voice with warmth and a little life.

Deleting tells is half the job. The other half is putting a person back in: a specific detail, a real
number, a name, an aside, an opinion, a sentence that runs a bit long because that's how the person
talks.

## 2. The tells, and the fix for each

Rule names in brackets are the Vale rules that catch the common forms. Items 2.8, 2.10, 2.11 and 2.13
are caught by reading, not by Vale. 2.16 and 2.17 have narrow Vale rules that only catch stock phrases.

### 2.1 Forced negation, or "correctio" [ForcedNegation, Antithesis]
Dismissing something obvious, then flipping to the "real" point as if it's a reveal.
Shapes: "It's not X, it's Y." / "This isn't just X. It's Y." / "You don't have an X problem, you have a
Y problem." / "Stop doing X. Start doing Y." / "Not X. Not Y. Just Z." / "More than just a..." /
"It's less about X and more about Y."
Fix: say Y. Drop the X you never believed anyway.
Exception: a contrast that is a real fact the reader needs ("Registration isn't open yet") stays, if it
reads naturally. A contrast used for rhythm or drama goes. If unsure, rewrite it.

### 2.2 Staccato and tricolon [Staccato]
Three clipped fragments in a row for rhythm. "Plan. Build. Ship." / "No fluff. No filler. No BS." Also
matched sets of three used as a closer, like "fast, simple and effective".
Fix: one normal sentence. Real people ramble a little, over-explain one thing and skip another.
Exception: a list of real items (three actual symptoms, three actual foods) is fine. A list used as a
drumbeat isn't. Vale also flags a real list written as fragments ("Mondays. Wednesdays. Fridays."), so
that one is a warning to keep with a reason.

### 2.3 Sensationalizing [Sensational]
A small tip framed as a turning point. "This will fundamentally change how you think about X." /
"Everything you knew about X is wrong." / "The only X you'll ever need." / "game-changer" /
"paradigm shift" / "changes everything".
Fix: say what it does, at its real size. Readers feel the gap between the claim and the idea and go
looking for the letdown.

### 2.4 False buildup [FalseBuildup]
A windup that promises a reveal and lands something obvious. "Here's the thing..." / "Here's what
nobody tells you:" / "And honestly?" / "The truth?" / "Want to know the secret?" / "Let that sink in." /
"Let's be clear." / "Let me explain."
Fix: delete the windup and start with the point.

### 2.5 Over-formal words [Formal]
A fancy word where a plain one works.
leverage, utilize -> use. navigate (a landscape) -> figure out. craft (a message) -> write.
cultivate -> build. harness the power of -> use. elevate -> lift. streamline -> simplify.
delve -> dig. seamless -> smooth. robust -> strong. empower -> help. foster -> build.
facilitate -> help. showcase -> show. unlock -> get. resonate with -> land with.
"a testament to" -> "proof of". "the ever-evolving landscape" -> say what actually changed.
"in today's fast-paced world" -> cut it. "embark on" -> start. meticulous -> careful.
Fix: the word the person would say to a friend.

### 2.6 Purple prose, especially "quietly" [PurpleProse]
Words that force a feeling the writing hasn't earned. The giveaway is "quietly": "it was quietly
falling apart", "I've been quietly building", "the industry is quietly changing". Also "silently
building" and "a quiet revolution".
Fix: cut it, or replace the mood word with the real detail that would create the mood.
Exception: literal use is fine ("sit quietly for a minute").

### 2.7 Em dashes [EmDash, error level]
No em dashes in anything a person reads. Use a period, a comma, or a plain " -- " in internal docs.
AI text uses more em dashes than professional writers do, so this one matters.

### 2.8 Missing contractions [read for it]
Write don't, it's, you're, we've, that's wherever a person would say them. Uncontracted copy reads
stiff. Exception: formal legal text, or a quote.

### 2.9 Generic openers, padding, hedging [GenericOpener, Padding, Hedging]
"I hope this finds you well." / "I wanted to reach out." / "Just checking in." / "It's important to
note that." / "At the end of the day." / "When it comes to." / "In order to." / "It seems that."
Fix: lead with the point. Cut the phrase and the sentence should mean the same thing.

### 2.10 Sameness across a batch [read the batch]
The worst measured tell isn't a phrase. It's the same shape written 40 times: one closing line on a
third of the captions, two people in identical rhythm. Before a batch ships, read all the openers in a
row, then all the closers. If three share a shape, change two. Each voice sounds like itself, not like
the others.

### 2.11 Uniform rhythm and brochure tone [read for it]
Every sentence the same length. Every paragraph three sentences. Every post ending on a moral.
Participial tails (", highlighting its importance", ", ensuring that..."). Copula dodging ("serves
as", "stands as", "boasts" instead of "is" and "has").
Fix: vary it the way speech varies.

### 2.12 Chat-window junk [MachineArtifacts, error level]
contentReference, oaicite, turn0search0, [cite: 1] and similar leftovers from chat tools. Delete
before anything ships.

### 2.13 Signposting and stacked credentials [read for it]
"Let's be clear." / "In this post, we'll cover..." / three credentials in a row before the point.
Fix: cut the signpost. Give one credential, the one that matters here.

### 2.14 Emoji overuse [EmojiOveruse]
Emoji stacked in a row, or four or more sprinkled through one short caption.
Bad: "Open house Saturday at ten (fire)(chair)(clap) come see us (face)". Good: "Open house Saturday
at ten (chair) Bring the wobbly one."
Fix: keep the one that carries a feeling, cut the rest. One or two where a person would put them is fine.

### 2.15 Summary closers [SummaryCloser]
A last paragraph that restates the post, opened with "In short," / "Overall," / "In conclusion," /
"To sum up," / "All in all," / "Ultimately," / "Bottom line:".
Bad: "In short, fix it before it breaks." Good: end on the last real detail, "Saturday's open house
is at 10."
Fix: delete the paragraph, or end on the detail before it.

### 2.16 Rhetorical questions [RhetoricalQuestion, narrow]
A question the writer answers in the next breath, or stacks three deep. "Sound familiar?" / "What if I
told you" / "Have you ever wondered" / "The result?" / "Why does this matter?"
A real question to the reader ("Ready to book?", "What time works Thursday?") is not a tell.
<!-- vale off -->
Bad: "Wobbly? Scratched? Faded? The result? Sam's chair looks new." Good: "Sam's chair looks new after one visit."
<!-- vale on -->
Fix: state the answer. Keep a question only if you want the reader to reply.

### 2.17 Over-explaining [OverExplaining]
Saying it, then announcing you'll say it again more simply. "In other words," / "That is to say," /
"Simply put," / "To put it another way," / "What this means is" / "Let me break this down" /
"In simple terms" / "As I mentioned above".
<!-- vale off -->
Bad: "Glue needs time. In other words, the joint gets strong while it sits, not while you work."
Good: "Glue needs time. The joint gets strong while it sits."
<!-- vale on -->
Fix: keep the first version, delete the restatement. Whether a whole paragraph explains too much is a
read-aloud call.

### 2.18 Overclaiming [Absolutes]
"Fully tested", "all files", "everything is", "completely verified", "guaranteed" claim completeness
that usually wasn't checked. Say what was actually checked, or drop the word.

## 3. What to do instead

- Write to one person, not an audience.
- Use the person's own words: their transcripts, their messages, how they actually talk.
- Concrete beats abstract. A name, a number, a day of the week, a food, a feeling in the body.
- Let one sentence run long and the next be short, because that's how people talk.
- Have an opinion. Say "I think" when it's a view.
- Facts stay as they are: prices, names, numbers, dosages, dates, claims someone already checked. The
  pass changes voice, never substance.

### 3.1 Shortening someone's own words

When the copy is the speaker's own words (a speech, a quote, their bio, their page text):
- Keep their words. Their phrasing is the point, even where yours would be tidier.
- Shorten by merging lines and using the full line width first. Cut words last.
- Cut only true repeats, where the same point is said twice. A line that carries a point stays.
- Keep a log of what you cut and check it against the source before hand-off. Put back any key line.
- Use contractions where they'd say them, and digits for numbers ("3 teams", not "three teams").

## 4. How it's checked

1. Save the copy to a file and run Vale with the skill's config (see SKILL.md). A run that reports
   "0 files" checked nothing. That is a fail, not a pass.
2. Fix every error. Fix every warning, or keep it with a one-line reason (a real list of three
   symptoms isn't staccato).
3. Do the read-aloud test (from the top of this file), and the batch read (2.10) if there is more than one piece.
4. Fixing existing copy: smallest edit that removes the tell. Never rewrite a section. Never change
   meaning. Cover every piece, no sampling. Log each edit as before / after / location.
5. The hand-off line carries the evidence, for example
   "humanizer pass: vale 0 errors, 0 warnings", or "... 1 warning kept: list of real symptoms".
   Without Vale: "humanizer pass: manual (Vale not installed)".

Known limits: Vale catches stock phrases, not judgment. A clean Vale run on flat, lifeless copy is
still a failure. The read-aloud test decides.

## 5. Sources

- Conor Boyland, "Download This 1 Free Claude Skill That Erases AI Slop From Everything You Write
  Forever" (Substack, April 2026): forced negation, staccato, sensationalizing, false buildup,
  over-formalization. Restated here in our own words.
- Conor Boyland's Instagram reel on correctio, tricolon and "quietly" (September 2026).
- Wikipedia, "Signs of AI writing": vocabulary clusters, negative parallelism, concluding summaries.
