# When to use many helpers

Most jobs need one helper, or none. A few jobs are different: sixty items to check, thirty interviews to read, a
list of every page that needs the same fix. For those, running a crowd of helpers in parallel is the right tool.

Claude Code can run a big batch of helpers from one plan. Anthropic calls these
[dynamic workflows](https://code.claude.com/docs/en/workflows). This page is about when that pays off and what shape
the work should take. The cost side is in [Spending wisely](SPENDING-WISELY.md), and the docs warn that one run can use
noticeably more of your plan than the same job done in a chat.

The examples use Harbour & Pine, a made-up furniture repair shop run by Dana.

## The trigger

Reach for a crowd when at least one of these is true:

- **Five or more items of the same kind.** Forty product pages, twelve customer emails, thirty photos.
- **The request says "all," "every" or "each."** "Check every page for the old phone number." The word is the clue: the
  job is a list, even if nobody wrote the list yet.
- **The stages depend on each other and each one is big.** Research feeds a plan, the plan feeds a draft, and each
  stage is its own chunk of work.

If none of those fit, don't. One page, one post or one decision is a chat. Steps that have to happen in a single
order with each waiting on the last gain nothing from a crowd.

## The phases

A big job moves through the same six phases. You don't always need all of them, but knowing the full list helps you
see what's missing.

| Phase | What happens | Who |
|---|---|---|
| 1. Ground | Gather the facts and the files. Settle what "done" means. Name the example to beat | One helper, or you |
| 2. Plan | Split the job into pieces and write one brief that every helper will use | One helper (`team-lead` is built for this) |
| 3. Make | Each helper does its piece, in parallel when the pieces don't depend on each other | Many helpers |
| 4. Expert pass | A specialist sharpens the finished draft: copy, design, offer | One or a few |
| 5. Critic | A helper that didn't make it compares it with the named example and names the biggest gap | `gauntlet-critic` |
| 6. Audit | An independent check on the real output: facts, links, the page on a phone | `fact-checker`, `qa-verifier`, `reality-checker` |

The first two phases are small and the third is large. That's the right way round. If you skip straight to Make,
every helper invents its own idea of what's wanted.

## Five shapes that work

### Content engine

*Many pieces from one source.* Dana films one long video about wobbly chairs. One helper writes the plan, then separate
helpers each draft a post, a caption and an email from it, and a different helper checks all of them against the
transcript. It works because the source is shared and every piece is similar.

### Research sweep

*Many sources, one question.* "What do other furniture repair shops charge for a chair re-glue?" Each helper reads
a few sources and reports facts with the link beside each, and one helper at the end combines and compares them. The
results are only as good as the sources, so every claim carries its link.

### Transcribe and absorb

*A pile of recordings or documents to turn into something usable.* Twenty customer calls become twenty transcripts
become one list of recurring complaints. Each helper handles one item, and a final helper does the counting. The
[house rule on counting](HOUSE-RULES.md) applies here: the count comes from the list, never from a helper's summary.

### Build pass

*The same change across many files.* Updating the opening hours on thirty pages. Helpers each take a handful, and an
independent helper opens each finished page. Try it on two or three pages first and read those results properly.

### Audit sweep

*The same check on many things.* Look at every page for broken links, missing alt text or wrong prices. This is the
easiest shape, because each check is small and has a clear pass or fail. It also fits a lighter, cheaper model.

## Two lessons that cost people money

### A bad brief spreads to every helper

Every helper in a crowd works from the same brief, so a mistake in it is made fifty times at once. Before you
launch, read the brief as if you were the helper: does it say what to read, what to return and when it's done? Then run
it on two or three items and read those results all the way through. Fixing the brief at that point costs one try.
Fixing it after the full run costs the whole run.

### Taste doesn't parallelise

Twelve helpers designing one poster give you twelve average posters. Judgment about what looks right, sounds right or
feels like the shop is a single person's job, and averaging many opinions removes the edge. Use the crowd for volume and
checking. Keep the voice, the layout and the final yes with one person.

## A simple way to start

1. Write down the done test and the example to beat.
2. Do three items by hand, or with one helper, and look at the results.
3. Write the brief from what you learned.
4. Run a small batch, check it, then the rest.
5. Finish with an independent audit on the real output, and log anything it finds in your
   [learning loop](LEARNING-LOOP.md).

## Running a workflow in Claude Code

A workflow is a small script that tells Claude Code how to split one big job across a group of helpers working at
the same time, and how to put their answers back together. You start it with one command, watch it run, and get one
result at the end. Everything above about briefs, phases and taste still applies. The script just does the
splitting and the gathering for you.

### Before your first run

Workflows are on every paid plan. On Pro, turn them on first: type `/config` and switch on **Dynamic workflows**.

### The one that ships with this plugin: expert review

Run it on a finished piece before it goes out:

```txt
/jonahs-stack-expert:expert-review drafts/chair-repair-page.md
```

You can give it a file path or paste the text straight after the command. Here's what happens:

1. **Read.** One helper opens the piece and works out what it is, who it's for and what it should get them to do.
   If it can't open the file, the run stops there and tells you why.
2. **Check.** Four reviewers read it at the same time, each through one lens: the facts (every price, date and
   claim traced to where it came from), plain words (AI tells and jargon, using the humanizer skill and the spelling
   and tone you saved at setup), will it work (is the next step clear, what would stop someone acting) and fresh eyes
   (a stranger reads it once on a phone). When the piece is a page, slides or a graphic, a fifth reviewer looks at
   the design.
3. **Merge.** One helper combines everything into a single fix list, worst first, with a verdict: ready to ship,
   fix these first, or needs another draft. It also lists anything a reviewer couldn't check, so a gap never passes
   as a clean result.

It's look-only, so it never changes, sends or publishes anything, and it uses seven helpers at most. Dana runs it on
the new chair repair page and gets back three fixes: a price that doesn't match her price list, a "same-day" promise
the shop can't always keep, and a booking button that sits below three paragraphs.

### The built-in one: deep research

Claude Code also comes with `/deep-research`. Give it a question, such as
`/deep-research what do furniture repair shops in small towns charge for a chair re-glue?`, and a group of helpers
searches the web at the same time, then one writes it up with the sources beside each claim. It needs web search
to be allowed.

### Watching a run

Type `/workflows` to see what's running, which phase it's in and how far along each helper is.

### What it costs

A workflow uses more of your plan than the same job in a chat, because every helper is a whole Claude working at
once. The runs count toward your plan usage and rate limits like any other chat. A rough guide to sizes:

| Size | Helpers | What to do |
|---|---|---|
| Small | 2 to 4 | Fine for most checks |
| Medium | 5 to 8 | The expert review sits here. Worth it for work going out the door |
| Large | More than 25 (or over 1.5 million tokens) | Claude Code shows a large-workflow warning. Run it on a few items first, as in "A simple way to start" above |

Claude Code runs up to 16 helpers at a time and queues the rest. More on keeping an eye on usage is in
[Spending wisely](SPENDING-WISELY.md).

### Switching workflows off

If you'd rather nobody on this computer starts one, add this to `~/.claude/settings.json` (keep what's already
there):

```json
{
  "disableWorkflows": true
}
```

Or set the environment variable `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. On Pro you can also leave **Dynamic workflows**
switched off in `/config`. To turn them back on, remove the line or the variable.
