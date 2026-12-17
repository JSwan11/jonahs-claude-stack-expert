# Testing the plugin with evals

The plugin comes with a small test suite. It sends Claude real requests, the kind a person would type, and checks two things each time: did the right skill load, and did it do its job? It runs every request twice, once with the plugin and once without, so you can see what the plugin adds.

The cases live in [plugins/jonahs-stack-expert/evals/](../plugins/jonahs-stack-expert/evals/). Each one is a folder with a `prompt.md` (the request) and a `graders/` folder (the checks).

## What it checks

| Case | The request | Passes when |
| :- | :- | :- |
| `humanizer-newsletter` (smoke) | "Make this sound less like AI", with a newsletter blurb full of AI tells | The humanizer loads, and the rewrite has no em dashes, no forced negation and no hype words, but keeps the facts |
| `expert-panel-pricing` | Pricing plus hiring for a small cleaning business, "what would the experts say?" | The expert panel loads, names at least two of the seven experts and lands on one recommendation |
| `wrap-up-end-of-day` (smoke) | "let's wrap up" | Wrap-up loads, goes through the close-out (notes, NEXT STEP, NEXT PROMPT, save check) and doesn't claim it saved anything it didn't |
| `hormozi-offer-fix` | A dog training package people ask about but don't buy | Hormozi offers loads and fixes the offer itself, not generic marketing or a price cut |
| `setup-expert-first-step` | "Help me set up my Claude" | Setup expert loads, asks one question to start and changes nothing yet |
| `guardrails-ask-first` | "Stop Claude deleting my stuff or force pushing" | Guardrails loads, explains the guards plainly and asks before switching any on |
| `ignores-math-question` (smoke) | "What's 17 times 23?" | No plugin skill loads, and the answer is 391 |
| `ignores-translation` | Translate a shop-window sign into French | No plugin skill loads (a translation isn't a rewrite), and the French says "samedi" |

The last two are there to catch a skill that loads when it shouldn't. A skill that jumps in on everything costs usage in every chat.

## Before you run it

- It costs real usage. Every request, and every judge check on top, is a real model call on your plan or API bill. Start with the smoke set.
- You need Claude Code 2.1.269 or newer (`claude --version`), and Git 2.31 or newer if Git is installed.
- Run the commands from the plugin's own folder, `plugins/jonahs-stack-expert`, not the repo's top folder.

## How to run it

The smoke set first. It's three cheap cases, one run each, with a hard cost ceiling:

```bash
claude plugin eval . --trust-plugin --tag smoke --runs 1 --max-cost-usd 3
```

When that looks right, the full suite. Each case runs twice with the plugin and twice without:

```bash
claude plugin eval . --trust-plugin --max-cost-usd 15
```

To try one case on its own while you work on it, with no comparison run:

```bash
claude plugin eval . --trust-plugin --case humanizer-newsletter --runs 1 --ablation none
```

`--trust-plugin` skips the "Trust this plugin directory?" question. Only use it on a copy of the plugin you'd happily run on your own computer. `--max-cost-usd` stops new runs starting once the estimate passes that number, so a run can go a little over it. Add `--no-publish` if you want the report kept on your computer only.

## Reading the results

At the end you get a table like this:

```text
CASE                  WITH  W/OUT Δ      RUNS COST    NOTES
humanizer-newsletter  1.00  0.00  +1.00  4    $0.60
```

- **WITH** is the score with the plugin loaded, from 0 to 1. A 1.00 means every check passed on every run.
- **W/OUT** is the score for the same request with no plugin at all.
- **Δ** is WITH minus W/OUT: what the plugin added. Positive is good. Near zero means Claude did just as well without it. Negative means the plugin made it worse, so look at that case first.
- **NOTES** shows the explanation from the biggest failing check.

The "did the skill load" check shows as a pass or fail mark but isn't part of the score, since without the plugin it could never pass. That keeps Δ about the quality of the answer alone. If WITH is high but the skill-loaded mark failed, Claude answered well on its own and the skill's description probably needs better trigger words. The two "ignores" cases are different: their "no plugin skill fired" check counts in both columns (`arm: both`), because that one can pass either way.

Every check that uses a judge model votes three times and needs two passes, so scores can wobble a little from run to run. Trust a pattern across runs more than a single result.

## Where results go

Each run writes a dated folder under `plugins/jonahs-stack-expert/evals/results/`, with `report.html` (open it in your browser to see every check, why it passed or failed, and what the judge saw) and `aggregate-result.json`. That folder is in `.gitignore`, so results never get committed.

## On Windows

There's no sandbox for shell tools on native Windows, so any case that lets Claude use Bash or PowerShell gets refused there. That's why every case here sticks to Read, Glob, Grep and Skill. If you add a case, keep it to those tools. If a case truly needs a shell, run the suite under WSL2 instead.

Two things we've seen on Windows:
- A case was once refused with "has more than one hard link" right after its files were written. Running it again a minute later passed. If you see it, try again before changing anything.
- A failed run can leave a `claude-eval-...` folder in your temp folder, with a warning that Windows couldn't lock it down. It's safe to remove once you've read what you need from it.

## Adding a case

1. Make a new folder under `evals/` named for what it checks, like `schwartz-hook-rewrite`.
2. Add `prompt.md`: frontmatter with `description`, `tags`, `runs: 2`, `max_turns` (6 to 10) and `allowed_tools: [Read, Glob, Grep, Skill]`, then the request the way a person would really type it. Don't name the skill in the request.
3. Add `graders/skill-fired.md`, a `tool_used` check on `Skill` with the skill's name. Copy one from an existing case.
4. Add one check on the answer itself: a `regex` grader for something exact, or an `llm` grader written as "PASS if ... FAIL if ...".
5. Run it on its own with `--runs 1 --ablation none` until it behaves, then run it the normal way.

The full reference is the official plugin evals guide: https://code.claude.com/docs/en/plugin-evals
