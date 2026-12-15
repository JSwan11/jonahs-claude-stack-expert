# How a job runs

Say you ask Claude for a new page, a proposal or a week of posts. This is the route that request takes
before you're told it's done. You don't have to manage any of it, but it helps to know where your say
counts and where the work gets checked.

To see one job go all the way through with real words on the page, open the [example job](example-job/01-request.md).

## The route at a glance

```mermaid
flowchart TD
    A["You ask for something"] --> B["Read the notes from last time"]
    B --> C["Write the brief and the done test"]
    C --> D{"How big is it?"}
    D -->|Small| E["Claude does it, or one helper"]
    D -->|Medium| F["Two to four helpers, in order"]
    D -->|Big| G["Team lead plans the steps"]
    F --> H["Check at every handoff"]
    G --> H
    H --> I["A checker who didn't make it"]
    E --> J["Run the done test"]
    J -->|Fails| E
    I -->|Fails| K["Back to the maker with the exact problem"]
    K --> H
    I -->|Passes| L["You say yes or ask for changes"]
    J -->|Passes| L
    L -->|Changes| C
    L -->|Yes| M["Wrap up: save and write notes"]
    M -.->|Next chat starts here| B
```

## 1. Start from the notes

Each project folder keeps a file called `PROGRESS.md`. The newest entry sits at the top and says what got
finished, what didn't, and what comes next. When you open a new chat in that folder, the plugin loads that
entry before you type anything.

So you can open with "carry on" and Claude knows what you mean. (On Windows this part needs Git for Windows, which is
free. The setup expert can install it with your yes.)

## 2. Write the brief

The brief is a short page that settles four things before anyone makes anything:

- **The goal,** in one sentence. Who it's for and what they should do next.
- **The facts,** and where each one came from. Anything missing gets a blank with a question beside it.
- **The limits.** Decisions already made, things to leave alone, promises you can't make.
- **The done test.** What somebody will open, click, count or read to find out if the job worked.

The done test matters most, and it gets written first. "Make the page good" can't fail, so it can't help you.
"A stranger can say what the shop fixes and how to get a price after ten seconds on a phone" can fail.

For work where quality is the whole point, the brief also names **the bar**: one real example, good enough
that you'd be proud to sit beside it. [QUALITY-CHECKS.md](QUALITY-CHECKS.md) explains why one example beats
a page of adjectives.

If the brief has holes, you'll get a question or two here. Answering them now costs you a minute. Finding out
after the page is built costs the page.

## 3. Pick the size

| Size | What it looks like | Who does it | How it's checked |
|---|---|---|---|
| Small | Fix a typo, look something up, change your hours on one page | Claude on its own, or one helper | One check that can fail, such as re-opening the page |
| Medium | A carousel, an email, a one-page quote | Two to four helpers, one after another | A check at each handoff, then one outside checker. Add a named bar when quality is the point |
| Big | A new site section, a launch, a full proposal | The `team-lead` helper runs it | All of that, plus a named bar and a blind comparison |

Two mistakes are easy to make here. One is putting six helpers on a typo. The other is asking one helper to
do strategy, words, design and code in a single breath, then wondering why it all feels a bit average.

If you aren't sure what size something is, type `/which-expert` and describe it. You'll get one name for a
small job, or a numbered chain for a bigger one.

## 4. Put the helpers in the right order

Each helper's work feeds the next one, so the order does a lot of the heavy lifting:

1. **Who it's for and what to say.** `brand-strategist` or `audience-voice-strategist`.
2. **How it's laid out and how it looks.** `ux-ui-designer` and `art-director`.
3. **The words.** `conversion-copywriter`, writing into a layout that already exists.
4. **The build.** `web-developer`, and `backend-engineer` if there's a login, a payment or a database.
5. **The check.** Somebody who did none of the above.

Swap steps 2 and 4 and you get a developer making design decisions by accident. It's the most common way a
page ends up working fine and looking like nobody chose anything.

Work that doesn't depend on other work can happen at the same time. Two helpers never edit the same file at once.

If the words are the whole job, as in [the example](example-job/01-request.md), they can come first.

## 5. Hand over properly

A helper starts fresh. It can't see your chat, so whatever it needs has to be in its brief. Every brief carries
the same six things:

1. The goal and the done test
2. Which files to read, by name
3. Decisions already made, and what to leave alone
4. What to bring back, with proof
5. What it must not do
6. A reminder to switch off anything it started

When the work comes back, the helper's own report counts as a claim. Claude opens the actual file, page or
picture behind it before passing it on. "I updated the page" and an updated page are two different things,
and you only want to pay for one of them.

## 6. Send it to somebody who didn't make it

When quality is the point, a fresh helper takes the finished draft through one or two expert playbooks and changes
only the lines that matter. Then the checks start.

The last check always belongs to a helper with no stake in the answer. It gets the finished piece and
whatever it's being checked against: the facts, the done test or the named bar. Nobody tells it how long the work took or
how hard anyone tried.

- Facts and promises go to `fact-checker`.
- Pages and apps go to `qa-verifier` and `reality-checker`, who open them at phone and desktop sizes.
- Work where quality is the point goes to `gauntlet-critic`, who compares it with the bar.

A fail goes back to the maker with the exact problem, and then it gets checked again. If the same problem comes
back three times, the team lead stops and looks at the brief. By then the plan is usually what's wrong.

## 7. You say yes

Helpers draft. You decide. Nothing gets sent, posted, paid for or deleted without your yes, and you'll only be
asked about things that are truly yours: your money, your accounts, your customers and your taste.

## 8. Wrap up

Type `/wrap-up` when the job's finished. It does five things:

1. Compares what you asked for with what's really in the files
2. Closes anything still running
3. Writes the new entry at the top of `PROGRESS.md`, including anything that didn't get done
4. Saves the work, and asks first before it sends anything to GitHub
5. Runs a save check that reads the files and says either `SAFE TO /clear` or `NOT YET`

The entry always ends with two lines: the one next step, and the exact sentence to paste into your next chat.
Then you start fresh, and the next chat picks up at step 1 with everything it needs.

## Where to go from here

- [QUALITY-CHECKS.md](QUALITY-CHECKS.md): each check, and what a fail looks like
- [SPENDING-WISELY.md](SPENDING-WISELY.md): strong work without burning through your plan
- [REELS.md](REELS.md): how a short video gets made
- [procedures](procedures/TEMPLATE.md): the same route written out step by step for six common jobs
