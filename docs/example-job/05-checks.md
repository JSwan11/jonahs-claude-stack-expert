# 5. The checks

> **Harbour & Pine, Dana and her customers are invented.** The checks are real. The helpers ran on these files, and
> their answers are pasted in as they came back.

Four checks, each one done by a fresh helper that didn't write the page and was given only what its check needed. Two of
them sent the page back. The fact check sent it back once. The blind comparison sent it back three times, and the page
never did beat the named bar.

## Check 1: the headline

A fresh helper, playing `gauntlet-critic` with the `hook-ladder` skill, got the page with its headline taken off and two
headlines marked A and B. It wasn't told which one was new. Five things a strong opening does, two points each, plus or
minus one for craft.

Its answer, as it came back:

```text
| Rung | A | B | Craft adjustment |
|---|---|---|---|
| 1. Topic | 2 | 2 | none |
| 2. Problem | 0 | 2 | none |
| 3. Sting | 0 | 2 | none |
| 4. Villain | 0 | 2 | none |
| 5. Loop | 0 | 0 | none |
| Craft | -1 | +1 | A: "Professional Chair Restoration" is brochure talk nobody says aloud. B: reads fast and sounds like a person. |
| Total | 1 | 9 | |

HOOK-LADDER: "Bring It Back to Life: Professional Chair Restoration" scored 1/10 blind, other 9, rungs: topic, fail
HOOK-LADDER: "Glued that chair twice and still won't let guests sit on it?" scored 9/10 blind, other 1, rungs: topic, problem, sting, villain, pass

B's biggest gap is that it has no loop, because it ends on the reader's situation and never opens a question only the page can answer, such as why the second gluing didn't hold.
```

A was the old headline and B the new one. The new one passes: 9 is over the bar of 8, and it beats the old one.

## Check 2: the facts

A fresh helper, playing `fact-checker`, got two files: the expert pass's second draft (the whole page, in
[the expert pass](04-expert-pass.md)) and the brief's facts. Nothing else. Its answer, as it came back:

```text
REFUSED

Four items can't be traced to the brief. The "nine out of ten" line is the hard one, because the brief says the opposite. I'm clearing or refusing only, not rewriting.

REFUSED ITEMS
1. "Nine out of ten chairs can be saved, so it's always worth asking." The brief says "Still blank: how many chairs turn out to be beyond saving. Dana doesn't keep count." The figure is invented. "Always worth asking" rests on it, and it edges toward an outcome promise, while Limits say no guarantee and no hint of one.
2. "Harbour & Pine" (eyebrow line and page title). No fact number gives a business name, and the brief never names the shop. Needs Dana's confirmation before it ships.
3. The photo specification: "One of the whole chair, one of the bit that's broken", the form labels "Photo of the whole chair / Photo of the broken bit", and "We need both photos to give you a proper answer." No F-number says what the photos should show or that both are required. The Goal section only says the visitor sends Dana "two photos", which is not a numbered fact.
4. Small descriptive details with no F-number (low risk, but not in the brief, so not cleared silently): "Legs, rungs and backs that rock, creak or pull apart"; "sagged or split" for cane seats; "It's fiddly work"; "then the wobble's back."
```

The helper also sent a line-by-line trace of every other claim to its fact number. That part is left out here to save
room. Everything else on the page traced.

### Where did the number come from?

Nobody meant to fib. The writer wanted to reassure people and reached for a line that sounds like something a repair shop
would say. It's believable, it's specific and it's made up. It also arrived in the **better** draft, which is why the fact
check always runs after the last person who touched the words.

Items 2 to 4 are a different kind of miss. The words were true, but the brief never wrote them down, so a checker had no
way to know.

### The fixes

- **Nine out of ten** came out. Something Dana already does went in, as its own short section:
  > **What if it isn't worth fixing?** Then Dana will say so, and all it's cost you is two photos.
- **The shop name, the two photos and the signs of a loose joint** went to Dana as three quick questions. Her answers
  became facts F13, F14 and F15 in [the brief](02-brief.md).
- **"It's fiddly work"** came out. Nothing was lost.

A different fresh helper checked the fixed page against the updated brief. The top of its answer, as it came back:

```text
VERDICT: CLEARED

Every claim on the page traces to a fact in the brief. Nothing is invented, no figure or unit is added, and nothing hints at a price or a guarantee. Two small lines are softer than the rest. They trace by chain, not word for word, and I'm clearing them with the reason shown (marked NOTE below).
```

It went on to trace every line. Its three notes were small ("before you load it into the car" is a figure of speech, "we'll
tell you" follows from Dana replying to every photo, and the reply channel isn't named), and it cleared all three.

## Check 3: the writing

The `humanizer` skill reads the copy out loud, then runs a free tool called Vale that looks for phrases that sound like a
machine. These are the real results from the files in this folder:

| File | Result |
|---|---|
| [First draft](03-first-draft.md) | 0 errors, 1 warning: use "careful" instead of "meticulous" |
| [Final copy](06-final-copy.md) | 0 errors, 0 warnings |

Look at that first row. A page that says nothing nearly got a clean sheet. The tool can spot a stiff word, and it can't
tell you the page forgot to mention that one chair is fine. No single check is enough, so there are four.

## Check 4: the blind comparison

The page doesn't exist yet, so there was nothing real to screenshot. Instead, the words were laid out in a plain phone
mock-up, 390 pixels wide, with grey boxes where photos would go. The named bar, the Quay Street Cycles booking page (also
made up), was laid out the same way so neither one got a better look. Both mock-ups are in [mockups/](mockups/).

Each round, a fresh helper playing `gauntlet-critic` got the two screenshots and the page's goal. Nothing about rounds,
earlier answers or effort. The page's screenshot kept the same name every time, so the file name gave nothing away.

**Round 1**, as it came back:

```text
VERDICT: reference still wins.
THE ONE BIGGEST GAP: the chair page has no photo block, so the visitor sees only text on the first screen and the "two photos" ask has nothing visual behind it. The bike page puts a captioned [Photo] placeholder (buckled wheel, then the same wheel true again) straight under the first button, and nothing like it appears anywhere on the chair page. On the chair page the long "Why the glue keeps letting go" explainer comes before the "What we fix" list and the steps, so the how-it-works steps sit about a screen and a half below the first button.
WHAT THE REFERENCE DOES THAT WE DO NOT: it shows the result in a before-and-after photo placed directly under the button and keeps the page to three short blocks (what we do, how it works, button), where the chair page puts more reading between the visitor and the second button.
WHAT I INSPECTED: D:/.../mockups/chair-page-phone.png against D:/.../mockups/quay-street-phone.png (images only, phone width; read the copy as shown, no HTML opened).
```

The fix: Dana sent a before and after pair from an old job, and it went under the button with a short caption. The
caption went through a fresh fact check of its own (`CLEARED`, against fact F16). Nothing else changed.

**Round 2**, as it came back:

```text
1. VERDICT: reference still wins.
2. THE ONE BIGGEST GAP: the chair page's first screen is longer and slower than the bike page's: the headline runs three lines and ends on a question ("...still won't let guests sit on it?"), and the screen below the button spends about two-thirds of a phone's height on explanation (a "Why the glue keeps letting go" section, a four-item "What we fix" list, a "We don't do full upholstery" disclaimer, a "What if it isn't worth fixing?" block) before the visitor reaches the button a second time. The page asks for two photos, but it never says how to take them or where they go. That makes it a long read before a small ask.
3. WHAT THE REFERENCE DOES THAT WE DO NOT: the bike page gives one instruction in the headline ("Book it in for tomorrow"), then a single short offer line, one button and a four-line list, so every section is short and the button comes back on screen quickly, while the chair page stacks four sections and long paragraphs between the first button and the second.
4. WHAT I INSPECTED: D:/.../mockups/chair-page-phone.png (artifact) against D:/.../mockups/quay-street-phone.png (bar), both read as images; no other files opened.
```

Two rounds were the plan. A third is a decision, so `team-lead` asked Dana, and she said yes. The fix: "How it works"
moved up under the photos, with a second button straight after it. No words changed, so the claims didn't need checking
again.

**Round 3**, as it came back:

```text
1. VERDICT: reference still wins.
2. THE ONE BIGGEST GAP: the hero headline is a 15-word question ("Glued that chair twice and still won't let guests sit on it?") that makes the visitor decode a problem before reaching the action, and the sentence under it ("Send two photos. Dana looks at every one herself and tells you if the chair's worth fixing, before you load it into the car.") spends its words on reassurance rather than naming the single thing to do and what they get back.
3. WHAT THE REFERENCE DOES THAT WE DO NOT: its headline states the offer in one plain line ("Book it in for tomorrow"), and the page then stops at a short list, a single "how it works" and a repeat button, so the first screen alone tells a stranger what to do next, while ours piles on the glue explainer, the "not worth fixing" section and the "no upholstery" disclaimer between the visitor and the second photo prompt.
4. WHAT I INSPECTED: D:/.../mockups/chair-page-phone.png (artifact) against D:/.../mockups/quay-street-phone.png (bar), viewed as phone screenshots only.
```

(The full file paths in the last line of each answer are shortened here.)

### Three rounds, and it still lost

That's where it stopped. Three rounds is the most this kind of check gets, because a round that just finds the next thing
can go on forever.

Look at what round 3 picked on: the headline that scored 9 out of 10 in check 1. The two checks ask different questions.
The headline check asks whether the opening line grabs the right reader. The blind comparison asks whether the whole page
beats one particular page, and that bike shop page wins on being short and direct. Both answers are honest. They don't
have to agree.

So `team-lead` took it to Dana: here's the best version, here's the one gap left, it's your call. She kept her headline,
because it's in her customers' own words, and said yes to the page as it stands. The gap went into the notes, so the
layout chat can test a shorter version against the bar.

## Against the done test

- [ ] A stranger can say what the shop fixes and what to do next. **Open.** None of the four checks asked a stranger,
  and round 3 says the first screen is slower than the bar's.
- [x] "Just one chair? That's fine." shows before the first scroll. In the mock-up it sits about a third of the way
  down the first phone screen.
- [x] Every claim points to a fact in the brief
- [x] The headline scored 8 or more (it scored 9)
- [ ] The page wins a blind comparison with the named bar. **Not met** after three rounds. Dana chose to go ahead
  anyway, and it's written down.

[Back: the expert pass](04-expert-pass.md) · [Next: the final copy](06-final-copy.md)
