export const meta = {
  name: 'expert-review',
  description: 'Checks a finished piece with up to five reviewers at once (facts, plain words, will it work, fresh eyes, and the look when it has one), then merges what they find into one ranked fix list.',
  whenToUse: 'Before a page, email, post, script or proposal goes out. Pass a file path or paste the text after the command.',
  phases: [
    { title: 'Read', detail: 'one helper opens the piece and works out what it is and who it is for' },
    { title: 'Check', detail: 'four or five reviewers look at it at the same time, each through one lens' },
    { title: 'Merge', detail: 'one helper turns everything they found into a single ranked fix list' },
  ],
}

// Expert review: one reader, up to five checkers in parallel, one merge. Seven helpers at most.
// Every helper is look-only. Nothing here writes, sends or publishes anything.

const COMMAND = '/jonahs-stack-expert:expert-review'
const HOW_TO_RUN =
  `Nothing to review yet. Run ${COMMAND} followed by a file path or the text itself, ` +
  `for example: ${COMMAND} drafts/chair-page.md`

function readInput(a) {
  const clean = (v) => (typeof v === 'string' ? v.trim() : '')
  if (typeof a === 'string') return { piece: clean(a), goal: '' }
  if (Array.isArray(a)) return { piece: a.map(clean).filter(Boolean).join('\n'), goal: '' }
  if (a && typeof a === 'object') {
    const piece = [a.piece, a.path, a.file, a.text].map(clean).find(Boolean) || ''
    return { piece, goal: clean(a.goal) }
  }
  return { piece: '', goal: '' }
}

const input = readInput(args)
if (!input.piece) {
  log(HOW_TO_RUN)
  return HOW_TO_RUN
}

const READ_SCHEMA = {
  type: 'object',
  properties: {
    opened: { type: 'boolean', description: 'True if you could read the whole piece.' },
    source: { type: 'string', enum: ['file', 'pasted'] },
    path: { type: 'string', description: 'The file or files you opened, one per line. Empty for pasted text.' },
    kind: { type: 'string', description: 'Web page, email, social post, video script, proposal, slide deck, or what it is.' },
    audience: { type: 'string', description: 'Who it is written for, in a few words.' },
    goal: { type: 'string', description: 'What it should get the reader to do.' },
    visual: { type: 'boolean', description: 'True when how it looks is part of the job: web pages, HTML, slides, graphics, images.' },
    problem: { type: 'string', description: 'Exactly what went wrong if you could not open it. Empty otherwise.' },
  },
  required: ['opened', 'source', 'path', 'kind', 'audience', 'goal', 'visual', 'problem'],
}

const SEVERITY = ['blocker', 'important', 'polish']

const FINDINGS_SCHEMA = {
  type: 'object',
  properties: {
    checked: { type: 'boolean', description: 'False if you could not do this check properly.' },
    couldNotCheck: { type: 'string', description: 'What you could not check and why. Empty if you checked everything.' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          where: { type: 'string', description: 'The exact words you mean, quoted, or where they sit.' },
          problem: { type: 'string' },
          fix: { type: 'string', description: 'The change to make, in one plain sentence.' },
          severity: { type: 'string', enum: SEVERITY },
          evidence: { type: 'string', description: 'What you looked at that shows this.' },
        },
        required: ['where', 'problem', 'fix', 'severity', 'evidence'],
      },
    },
  },
  required: ['checked', 'couldNotCheck', 'findings'],
}

const MERGE_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['ready to ship', 'fix these first', 'needs another draft'] },
    summary: { type: 'string', description: 'Two or three plain sentences for the owner.' },
    fixes: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          rank: { type: 'integer' },
          severity: { type: 'string', enum: SEVERITY },
          where: { type: 'string' },
          problem: { type: 'string' },
          fix: { type: 'string' },
          raisedBy: { type: 'array', items: { type: 'string' } },
        },
        required: ['rank', 'severity', 'where', 'problem', 'fix', 'raisedBy'],
      },
    },
    disagreements: { type: 'array', items: { type: 'string' } },
    notChecked: { type: 'array', items: { type: 'string' } },
  },
  required: ['verdict', 'summary', 'fixes', 'disagreements', 'notChecked'],
}

// A kit helper (agentType) might be missing in an older install. If it is, a general helper does the check.
async function ask(prompt, opts) {
  if (!opts.agentType) return agent(prompt, opts)
  try {
    return await agent(prompt, opts)
  } catch (e) {
    log(`${opts.label}: the ${opts.agentType} helper wasn't available, so a general helper did this check`)
    const { agentType, ...plain } = opts
    return agent(prompt, plain)
  }
}

phase('Read')
const goalLine = input.goal ? `\nThe person says its job is: ${input.goal}` : ''
const read = await agent(
  `Someone wants a finished piece reviewed before it goes out. Their input is between the lines below. ` +
    `It's a path to a file, several paths (one per line), or the piece itself pasted in. ` +
    `If it's a path, open the file and read it to the end. If it's a folder, find the main file in it. ` +
    `Don't change, create or delete anything.\n` +
    `Then say what kind of piece it is, who it's for and what it should get the reader to do. ` +
    `Set visual to true only when how it looks is part of the job. ` +
    `If you can't open it, set opened to false and say exactly what went wrong in problem.${goalLine}\n` +
    `---\n${input.piece}\n---`,
  { label: 'Read the piece', phase: 'Read', schema: READ_SCHEMA, effort: 'low' },
)

if (!read) return 'The first helper didn\'t come back, so nothing was checked. Run it again.'
if (!read.opened) {
  const why = read.problem || 'no reason given'
  log(`Stopped: couldn't open the piece (${why})`)
  return `Couldn't open the piece, so nothing was checked: ${why}`
}

const pieceRef =
  read.source === 'file'
    ? `The piece is in this file (or these files): ${read.path}. Open it and read it to the end.`
    : `The piece, exactly as it was pasted:\n---\n${input.piece}\n---`
const context =
  `It's a ${read.kind} for ${read.audience}. Its job: ${input.goal || read.goal}.`
const rules =
  `Look only: don't change, create or delete any file, and don't send or publish anything. ` +
  `Stop anything you start before you finish. ` +
  `Quote the exact words in "where" for every finding, and only flag what you can point at. ` +
  `Severity: blocker means it's wrong, risky, or would embarrass the business if it went out; ` +
  `important means it'll cost readers or trust; polish means it's worth fixing if there's time. ` +
  `An empty findings list is a fine answer. Don't pad it. ` +
  `If you couldn't do the check properly, set checked to false and say why in couldNotCheck.`

const CHECKERS = [
  {
    label: 'Facts',
    agentType: 'jonahs-stack-expert:fact-checker',
    lens:
      `Check every claim a reader could hold the business to: numbers, prices, dates, names, results, ` +
      `quotes, comparisons, health or money claims, and links. For each one, find where it comes from: ` +
      `files near the piece, a file it names, or the page it links to. Flag anything you can't trace, ` +
      `anything that claims more than the source says, and any private detail that shouldn't be public. ` +
      `Say where you looked.`,
  },
  {
    label: 'Plain words',
    lens:
      `Load the humanizer skill from this plugin (jonahs-stack-expert:humanizer) and read its rulebook, ` +
      `references/RULES.md, in full. The skill also lists the spelling and tone the person saved at setup, ` +
      `if they set them. Check the piece against it: AI tells, hype words, jargon a customer wouldn't use, ` +
      `sentences too long to say out loud, and spelling that doesn't match their saved choice. ` +
      `If the piece is already a .md file and Vale is installed, you can run the skill's Vale check on it. ` +
      `Otherwise read it against the rulebook by hand, and say which you did in evidence.`,
  },
  {
    label: 'Will it work',
    lens:
      `Read it as the person it's for. Within a few seconds, is it clear what this is and who it's for? ` +
      `Is there one clear next step, and is it easy to take? What doubt would stop a reader from acting, ` +
      `and does the piece answer it? Is the strongest reason buried? ` +
      `Flag only what would change whether someone acts.`,
  },
  {
    label: 'Look and layout',
    agentType: 'jonahs-stack-expert:design-critic',
    visualOnly: true,
    lens:
      `Judge how it looks, not what it says: hierarchy, spacing, type, contrast, alignment, anything ` +
      `cluttered or template-like, and how it holds up on a phone. If you can view it rendered at desktop ` +
      `and phone width, do. If you can only read the markup, say so in couldNotCheck.`,
  },
  {
    label: 'Fresh eyes',
    lens:
      `You've never heard of this business. Read the piece once, top to bottom, the way someone in its ` +
      `audience would on their phone. Note what you think it's offering, the moment you got confused or ` +
      `lost interest, any word you had to guess at, and whether you'd take the next step. ` +
      `Turn each snag into a finding.`,
  },
]

phase('Check')
const active = CHECKERS.filter((c) => read.visual || !c.visualOnly)
const skipped = CHECKERS.filter((c) => !active.includes(c)).map((c) => c.label)
if (skipped.length) log(`Skipped ${skipped.join(', ')}: how this piece looks isn't part of the job`)

const results = await parallel(
  active.map((c) => () =>
    ask(`You're the "${c.label}" reviewer on a piece that's about to go out.\n${pieceRef}\n${context}\n\n${c.lens}\n\n${rules}`, {
      label: c.label,
      phase: 'Check',
      schema: FINDINGS_SCHEMA,
      ...(c.agentType ? { agentType: c.agentType } : {}),
    }),
  ),
)

const reports = active.map((c, i) => ({ label: c.label, report: results[i] }))
const returned = reports.filter((r) => r.report)
const notChecked = []
for (const r of reports) {
  if (!r.report) notChecked.push(`${r.label}: the reviewer didn't come back`)
  else if (!r.report.checked || r.report.couldNotCheck) {
    notChecked.push(`${r.label}: ${r.report.couldNotCheck || 'could not finish the check'}`)
  }
}
const checked = returned.map((r) => r.label)

if (!returned.length) {
  return `No checker came back, so there's no fix list. Nothing was changed. Run it again.`
}

const total = returned.reduce((n, r) => n + (r.report.findings || []).length, 0)
if (total === 0) {
  log('No reviewer found anything to fix, so the merge step was skipped')
  return {
    verdict: notChecked.length ? 'not fully checked' : 'ready to ship',
    summary: notChecked.length
      ? 'Nobody found a problem, but some checks did not finish. See notChecked before it goes out.'
      : 'Every reviewer read it and none found anything to fix.',
    fixes: [],
    disagreements: [],
    notChecked,
    checked,
    skipped,
  }
}

phase('Merge')
const findingsText = returned
  .map((r) => `## ${r.label}\n${JSON.stringify(r.report.findings, null, 1)}`)
  .join('\n\n')
const merged = await agent(
  `${returned.length} reviewers each checked the same piece through a different lens. ` +
    `Turn what they found into one fix list the owner can work down from the top.\n${pieceRef}\n${context}\n\n` +
    `- Combine findings that are about the same thing. Keep the clearest fix and list every reviewer that raised it in raisedBy.\n` +
    `- Drop anything that's only taste and wouldn't change how a reader takes it.\n` +
    `- Rank blockers first, then important, then polish. Within each, put first what affects the most readers.\n` +
    `- Where reviewers disagree, don't pick quietly. Put each one in disagreements in a sentence.\n` +
    `- Verdict: "ready to ship" only with no blockers and no important fixes; "needs another draft" if the main ` +
    `message or offer doesn't work; otherwise "fix these first".\n` +
    `- Write every line in plain words a busy owner can act on. You may open the piece to check a quote. Don't change anything.\n\n` +
    `Checks that didn't finish (copy each into notChecked):\n${notChecked.join('\n') || 'none'}\n\n${findingsText}`,
  { label: 'Merge', phase: 'Merge', schema: MERGE_SCHEMA },
)

if (!merged) {
  return {
    verdict: 'not merged',
    summary: 'The reviewers finished but the merge step did not come back. Their findings are below, unranked.',
    fixes: returned.flatMap((r) => (r.report.findings || []).map((f) => ({ ...f, raisedBy: [r.label] }))),
    disagreements: [],
    notChecked,
    checked,
    skipped,
  }
}

return { ...merged, checked, skipped }
