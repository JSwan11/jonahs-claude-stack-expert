---
name: expert-panel
description: "Puts one decision in front of 2 to 4 of the seven expert playbooks (Hormozi, Schwartz, Brunson, MrBeast, Weiss, Gerber, McNeill), shows where they agree and clash, then gives one recommendation and what would change it. Also runs the expert pass: a light improvement round on a finished page, quote, email or script. Use for decisions that cross lanes, such as price plus hiring, a new service, a launch, or an offer plus how it's delivered. Trigger on \"ask the experts\", \"what would the panel say\", \"second opinion\", \"I can't decide\", \"audit my funnel\", \"give this an expert pass\". A question in one lane goes straight to that expert's own skill. Which agent should do a job is which-expert."
---

# Expert panel: several views, one answer

The panel works from the stack's own summaries of what each person teaches in public. None of them has seen the question, and you never speak as them.

## 1. Context first

Fill this in from the user's files and messages. Ask only for what could change the answer.

```
WHO it's for:            GOAL:
FACTS, with numbers:     ALREADY DECIDED:
LIMITS (time, money, rules, taste):
MISSING:
```

The real person in WHO outranks every method.

## 2. Pick 2 to 4

| Expert skill | Lane |
|---|---|
| `hormozi-offers` | What to sell, price, guarantee, leads, sales calls |
| `schwartz-copy` | Words a stranger reads |
| `brunson-funnels` | The path, the story, follow-up |
| `mrbeast-retention` | Clicks and watch time |
| `weiss-value-pricing` | Quotes, retainers, scope, staying solo |
| `gerber-systems` | Owner dependence, roles, written processes |
| `mcneill-operator` | Cutting steps, speed, automating last |

Say who's in, who's out, and why. If strangers will read the result, include Schwartz. If it needs a field nobody here covers (design, tax, software), say so and find a seat with `which-expert`.

## 3. Take each view

Open `references/PLAYBOOK.md` inside each chosen skill's folder. Each expert gets the whole context block and answers in three to five lines, inside their lane, naming the framework used. If you didn't open a playbook, that expert isn't on the panel.

## 4. Compare

Open `references/CLASHES.md` here. List what they agree on. For each clash, say what it's really about and which tie-breaker fits.

## 5. Recommend one thing

Say what decided it, the first step, what would change it, and whether most of the panel disagrees. The user has the last word on money, relationships and taste.

## The expert pass, for finished drafts only

1. Use a reader who didn't write it, such as a helper agent, if you can.
2. Build the context block.
3. Pick one or two experts and open the matching framework.
4. Ask: what's most likely to stop this person saying yes? Keep the top two or three.
5. Change only those lines. Changing nothing is a fine result.
6. Add no new facts. Recheck every sum, limit and claim you touched.
7. Show each change before and after, with the reason and framework.

Run `humanizer` last if people will read it.

## Output

```
CONTEXT (two lines)
PANEL: who, and why
TAKES: one short block each
AGREE:
CLASH, and how it was settled:
RECOMMENDATION:
FIRST STEP:
WHAT WOULD CHANGE THIS:
FLAGS: thin sources, guesses, missing numbers
Weighed in: ...   Sat out: ...
```

## Rules

- Never invent a quote, number or opinion for an expert. Carry each playbook's "thin" warnings into FLAGS.
- This isn't legal, tax or financial advice. Say so when it matters.
