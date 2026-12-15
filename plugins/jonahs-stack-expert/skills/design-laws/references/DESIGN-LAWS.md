# Design Laws
The craft laws every design helper checks before it hands off a look. 205 rules: 88 floors, 117 defaults. Built
15-20 Nov 2026 from published standards and research (sources below), then tightened in real use. This file
covers what a finished design has to pass. How to work (references first, an identity drawn from the client, a phone
check) is in the design-laws skill.
## Floors and defaults: read this first
- Every rule is a floor or a default (the Kind column). A floor is something that breaks for the person using the design:
  contrast, targets, legibility, accessibility, safety, truth, or a page, print or upload that simply fails. One more
  floor guards against generic work: A6, the independent crit, run on a stripped render so the client's photos, colours
  and words can't carry it. Every other anti-generic check is a default the maker grades, so without A6 a template
  page could pass.
- A floor never bends, and one floor fail blocks the hand-off. A floor holds a house number only where that number marks
  the point something breaks (T4's 12px, T14's 24px, S8's 8px, L7's 25%). A best-fit range is a default; the floor is
  the outer edge where it breaks, as with T5's 80 characters against T16's 45-75.
- Defaults are our best general call. The A1 design idea may bend one: list its ID with a one-line reason tied to A1.
  A bend with no reason counts as a fail. A bend of A2, A5, X6, X14, X18 or L2 counts only when the A6 judge accepts
  the reason.
- A1 and U4 are defaults because nothing breaks for the user without them. A1 is still needed in practice, since A6
  can't pass without an A1 sentence to judge against. U4's writing rules apply anyway through the humanizer rules.
- The hand-off line, exactly:
  `DESIGN-LAWS: floors N/M pass, fails: <ids or none>; bends: <ids + one-line reason tied to A1, or none>; crit: <judge seat> pass|fail`
- Client documents (surfaces doc, print and deck) add two fields and name the surface:
  `DESIGN-LAWS: doc floors N/M pass, fails: ...; bends: ...; scan: PDF-FLOORS 0 fails; reviews: art director + information designer (client notes given); crit: <judge seat> pass|fail`
  - `scan:` comes from measuring the delivered PDF itself for C1 (contrast), T4 (smallest text) and L6 (image
    resolution), so floors are read from the real file, not attested. A waived break or logo exemption is named in
    the bends list.
  - `reviews:` both seats ran, and both were handed the client's own notes first. What the client asked for in
    writing beats a reviewer's preference: a reviewer change that would undo a client ask goes back to the client as
    a question, never into the build.
  - `crit: pending` is not a hand-off. A crit skip reads `crit: skipped (<reason>)`, and only the owner can make that call.

## Quick run: the top 20 checks
Run these on every hand-off, phone width first. Then run the sections the surface index names for your surface.
1. C1 Every text pair 4.5:1, large text 3:1, measured with a checker.
2. C2 Input borders, focus rings, meaningful icons and chart lines 3:1.
3. I1 Targets 24x24 CSS px or more; on mobile and for the primary action 44 minimum, 48 in Android apps.
4. I2, I15 and I16 Tab through: everything works by keyboard with no trap, and a ring 2px or thicker at 3:1 never hides.
   Then axe shows no serious or critical findings, and a screen reader reads every heading, label, state and status.
5. L4 At 375px and at 320px: no sideways scroll, nothing clipped or lost.
6. A6 A judge who didn't make it restates the idea from the render alone (a mismatch with A1 fails), then runs the A2
   swap on a stripped render (greyscale, placeholder photos and copy): a fit fails.
7. H1 (default) Blur the screenshot 5-10px: one thing reads first.
8. H2 (default) At most one solid button per screen or slide.
9. S1 and S2 (defaults) Every gap comes from the scale, and gaps between groups are at least 2x the gaps inside them.
10. T7 (default) Centred stacks are 3 lines or fewer, and there's no centred text inside cards, forms or tables.
11. T5 No body line passes 80 characters. T16 (default) sets max-width 50-54ch for lines of 45-75.
12. T2 (default) 4 text sizes or fewer per screen, all from one scale (T3).
13. C6 Every colour-coded state also has a word or an icon.
14. C8 Text on photos is measured at the lightest spot under it.
15. F1 Every state works in the build, stacked states included. F11 (default) writes them as parallel regions and draws them.
16. I8 Errors sit next to their field and say how to fix it.
17. G6 Never poor at p75: LCP 4 s, INP 500 ms, CLS 0.25, lab TBT 600 ms. G13 (default) aims for 2.5 s, 200 ms, 0.1.
18. M3 Nothing flashes over 3 times a second unless it covers under a quarter of WCAG's 341x256 field.
19. X Sweep the AI tells: floor tells fixed, default tells fixed or bent with an A1 reason.
20. Your surface's floors (the surface index's floors column): reel V3 and L5, email E2, print P1, deck D4, dashboard
    N2, social L7, 16:9 video W1, thumbnail W3, podcast art K2, avatar or highlight cover K3, multi-page document R4,
    native app Y1, paid ad Q2, merch J2.
21. The owner's eye (v10, from real client corrections; the owner spots these first, so you must): T18 line breaks follow meaning;
    L10 no forced narrow column; L11 no dead space; S13 the same gap for the same job; L12 alignment fits the
    block; H10 one kicker style; B10 every mark whole and sharp at 200%; G14 the crop holds the whole subject;
    D5 fewer pages when nothing key is lost. Look at the real render, every page or screen, phone width too.

## How to use it
- Find your surface in the surface index. Run the top 20, then every rule tagged with your surface or `all`.
- Aim at a named bar: BAR-LIBRARY.md (in this skill) holds one or two world-class pieces per surface, with why each works.
  Measure on a real screenshot or proof; don't eyeball the numbers.
- The client's brand beats a default only on brand-owned things (their colours, logo, typeface). It never beats a floor,
  though a floor's own exemptions still hold: C1 exempts text in a logo, so a client's wordmark keeps its colours.
- IDs are never renumbered or reused. Every change is noted with its reason.
- For key: `web` sites and web apps, `mob` phone width (375 and 320), `data` dashboards and charts, `deck` slides and
  one-pagers, `print` handouts, sheets and signs, `social` feed posts and carousels, `video` 9:16 frames, covers and
  captions, `wide` 16:9 video, `thumb` video thumbnails, `podcast` podcast cover art, `circle` avatars and highlight
  covers, `doc` multi-page documents such as proposals, invoices and reports, `app` native iOS and Android apps, `ad`
  paid ads, `merch` apparel and printed merch, `email`, `all` every surface.
- Src key. Standards and platforms: W3 WCAG 2.2, AP Apple Human Interface Guidelines, MD3 Material Design 3 (tokens and
  motion patterns as built into Flutter), AD Android developer docs, W3I W3C Internationalization, SX W3C SCXML, MDN
  Mozilla, WD web.dev (Google), LH Lighthouse docs (Google), GS Google Search Central, WK WebKit, GV GOV.UK Design
  System, ER EBU R 95 (TV safe areas), YT YouTube Help, PC Apple Podcasts for Creators, GA Google Ads Help, AG W3C
  WAI-ARIA Authoring Practices Guide, AX Deque axe-core docs. Research and craft: NN Nielsen
  Norman Group, LX Laws of UX, WT Wertheimer 1923, PA Palmer 1992 (common region), BT Butterick, BY Baymard, RU
  Refactoring UI, TB Tim Brown, VG Vercel Web Interface Guidelines, VT Vitsoe (Dieter Rams), VC The Vignelli Canon 2010,
  PR Paul Rand 1991, EB Ehrenberg-Bass Institute (distinctive assets), FW Stephen Few (Perceptual Edge), DW Datawrapper,
  AR Kamali et al. 2024, NF Netflix Timed Text Style Guide, NW National Wildlife Federation brand photo guide (a
  published imagery brief), MC Mailchimp, US USSC Foundation sign standards 2018, MS Microsoft, FTC US Federal Trade
  Commission. Ours: DB our demo-build workflow, JC the owner's own corrections from design reviews, H house number (our call; change it when evidence says otherwise).
- A star (`MT*`) means the source was seen through search only: confirm before you lean on the number. Starred: SF
  spec.fm 8pt grid, MT Meta safe-zone diagram and ad specs, MD2 Material Design 2, KW Kawasaki, LT Litmus, IG Instagram grid
  reports, CB Competition Bureau Canada, BR Bringhurst, TF Tufte, HV Sagi Haviv (Chermayeff & Geismar & Haviv). A star
  on one rule's source (`DW*`) means that rule's page was seen through search only.

## Terms
Two of these came from posts by Zander Whitehurst (alignment) and Steve Ruiz (state machines); the sources named
here back them.
| Term | Meaning | Src |
|---|---|---|
| Design idea | One sentence, drawn from the client's own world, that the look is built to say. Type, colour, imagery and layout each trace back to it. Vignelli calls the search for a project's meaning the first step of any job. | VC |
| Bend | A default set aside on purpose because the A1 idea calls for it, listed in the hand-off with a one-line reason. A bend of A2, A5, X6, X14, X18 or L2 also needs the A6 judge's yes. | H |
| Independent crit | A6's check. A judge seat that didn't make the work (Gauntlet Critic, Design Critic or Reality Checker) reads the A1 sentence and runs the A2 swap on a stripped render: greyscale, placeholder photos and placeholder copy, so only type, layout, composition and the signature device are left. | H |
| Alignment anchor | A distinct alignment edge or axis that lines and elements line up on: a left edge, a right edge or a centre axis. Flush-left text shares one left edge. Centred lines share one centre axis, so a centred stack is one anchor; it still reads looser than flush-left because every line starts somewhere new, which is why T7 keeps centred stacks short. The column edges of one S11 grid count as one anchor too. | BT, AP |
| Proximity | Things close together read as one group. Wertheimer: the grouping with "the smallest interval" wins. | WT |
| Grouping | The eye bundles parts into wholes by proximity, by similarity (like parts band together) and by a shared container, which Palmer named common region. Reach for space first, then a tint, then a border (L1). | WT, PA, AP |
| Explicit state machine | A written table of every state a component can be in and the moves allowed between them. Each state reacts to events through transitions; a guard condition can block a move. States that can be true at once (hovered and focused) go in parallel regions, each with its own states, which SCXML calls parallel states. Implicit means the same states live as loose flags in code, so impossible mixes (loading and error at once) slip through. | SX |
| State layer | A see-through overlay of the content colour that marks a state: hover 8%, focus 10%, pressed 10%, dragged 16%. | MD3 |
| Measure | Line length in characters, spaces included. | BT |
| Legibility index | Feet of reading distance per inch of capital height. USSC's Table 4 gives one per lighting, letter style and colour pair; 30 is their average. | US |
| p75 | The 75th percentile of real visits (field data): 3 in 4 are at least this good. A page with no traffic yet uses the lab run. | WD |
| Lab run | Lighthouse mobile at its defaults: simulated Slow 4G (150 ms round trip, 1.6 Mbps down) and a 4x CPU slowdown. TBT stands in for INP, which needs a real user. Take the median of 3 runs (house). | LH, WD |
| Safe zone | The part of a 9:16 frame that app buttons and captions don't cover. | MT* |

## Surface index
| Surface | Run these sections | Floors to check first | Key defaults |
|---|---|---|---|
| web | A H T S C L I F U M G B X | A6, C1, C2, I1, I2, I4, I16, G4, G6 | A2, I3, L2, G5 |
| mob | Everything web runs | L4, S8, S10, I1, I6, T4 | A3, T17 |
| data | A H T S C N, plus F1-F3 | N2, C2, C6 | N1, N3, N4, N8-N10 |
| deck | A H T S C L D X | T4, D4, P5 | A3, T17, L3, S5, D1-D3 |
| print | A T S C P, plus B for logos | P1-P3, P5, T4, T5, T6, C6 | P4, T15, T17 |
| social | A H T S C L V X | L7, V1 | A3, L3, V2 |
| video | A T C L M V | L5, L7, C8, M3, V1, V3 | T17 |
| email | A H T C U G E | E1-E3, E5, G2, G3, F4 | E4, E6 |
| wide | A T C L M V W | W1, C8, M3, V3 | none |
| thumb | A H T C G W | W2-W4, C1 | none |
| podcast | A T C B K | K1, K2, C1 | none |
| circle | A C B K | K3, K4 | B1 |
| doc | A H T S C N P R | R1, R4, T4, P3, P5, N5, N7 | T17 |
| app | A H T S C L I F U M G B Y | Y1, Y2, I1, I15, I16, C1 | C10 |
| ad | A H T C L G Q X | Q1, Q2, L7, N7, X19 | none |
| merch | A T C B J | J1, J2 | B6 |
Section A runs on every surface. Forms and states (F), motion (M), brand marks and icons (B) and imagery (G) are topic
sections: run them on any surface that has forms, motion, a logo, icons or photos. The floors column holds floors only,
and they never bend. Key defaults can bend like any default, with a reason tied to A1.

## 1. Idea and distinction (A)
A1 to A5 are defaults, since nothing breaks for the user without them. A6 is the floor that keeps them honest: the maker
doesn't get to grade their own distinctiveness.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| A1 | One design idea, from the client's world. | The spec states one sentence drawn from the client's own world (their place, history, sport, craft or their customers' words). Type, colour, imagery and layout each get one line saying how they trace to it. A choice that traces to nothing gets changed or reasoned. | all | VC, H | default |
| A2 | Logo-swap test, run stripped. | Name two real competitors in the spec. Strip the hero or cover: greyscale, every photo swapped for a flat grey placeholder, every line of copy swapped for neutral placeholder text of the same length, and each competitor's logo in turn where the client's sits. Only type, layout, composition and the signature device (A5) are left. If the stripped page still fits either competitor, it fails: change type, layout, composition or the device until it doesn't. Photos and colour can't pass it on their own. | all | EB, H | default |
| A3 | Heroes and covers have real scale contrast. | On a hero, cover slide, carousel frame 1 or reel cover, display text is at least 3x the body size on desktop, decks and print covers, and at least 2x at phone width. For scale: Apple's Large Title is 2x Body (34/17pt) and Material's Display Large is 3.6x Body Large (57/16). | web mob deck social print video | AP, MD3, H | default |
| A4 | Images start from a written brief. | Before any shoot, pick or generation, the spec sets four lines: subject (who, doing what, where), light (natural or set, direction, hard or soft, time of day), crop (shot distances, and where the subject sits against the text), grade (warmth, contrast, saturation, one preset for the set). Lay every image on one contact sheet and check each against all four. | all | NW, DB, H | default |
| A5 | One signature device, used on purpose. | The spec names one device that's this client's own (a shape, a crop, a rule line, a type treatment) and the 3 or more places it appears. It isn't one already used for another client. | web mob deck social | DB, H | default |
| A6 | Someone other than the maker judges distinctiveness. | A judge seat that didn't make the work (Gauntlet Critic, Design Critic or Reality Checker) reads the A1 sentence and the two competitors named in A2 (if none are named, the judge names two). Before reading anything, the judge looks at the render alone and writes in one sentence what it says; a sentence that doesn't match A1 fails (the cold restate, from D&AD's "a simple idea beautifully realised"). The judge then runs the A2 swap on a stripped render, greyscale with placeholder photos and copy and each competitor's logo in turn: would the page fit either one? A fit fails and blocks the hand-off, and so does a missing A1 sentence. The judge also rules on every bend of A2, A5, X6, X14, X18 and L2: a bend counts only if the judge accepts its reason. Report it as `crit: <judge seat> pass` or `fail`. | all | EB, H | floor |
| A7 | A new look is chosen from several, not taken first. | Any new look (a new identity, template, cover, landing page or carousel series; not a revision of an approved chassis) starts from at least 4 rendered directions, as images, not descriptions. Each pair differs on two or more of: type family, grid, colour, image treatment. The maker writes one line on why each loser lost, and the A6 judge or the owner picks, never the maker alone. Log the directions and kill lines beside the spec. Studios that do this: Work & Co's "a hundred versions", Apple's build-review-redesign cycles; the 4 is a house number. | all | H | default |
| A8 | Every choice has a reason. | The spec gives each type, colour, grid and image choice a one-line reason that cites A1 or the client's notes. The A6 judge picks 5 choices at random: one without a reason fails the default. TDC juror Cat How: "craft without purpose is decoration". | all | H | default |

## 2. Hierarchy (H)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| H1 | One focal point per screen. | Blur the screenshot 5-10px: one thing reads first, and no more than 2 elements are large. | all | NN | default |
| H2 | One primary action per screen or slide. | Count solid-filled buttons in view: at most 1 (decks and social posts often have none). The rest are outline buttons or text links. | web mob deck social email | NN, LX | default |
| H3 | Emphasise by turning the other things down. | Max 3 text contrast levels per screen: primary, secondary, muted. | all | RU, NN | default |
| H4 | Labels are a last resort. | No "Label: value" pair where the value explains itself (price, email, phone, date). | web mob deck social data | RU | default |
| H5 | The biggest thing is the most important thing. | Point at the largest text on screen. Is it the main message? Heading tags don't set size. | all | RU | default |
| H6 | Keep choices few. | Top-level nav has 7 items or fewer; one decision offers 4 options or fewer (both house numbers). The recommended option is highlighted. | web mob deck | H, LX | default |
| H7 | Put what matters first or last. | In nav and lists, the key item sits at the start or the end, never buried in the middle. | web mob deck social | LX | default |
| H8 | Same look, same job. | One link style across the project, used the same way on every page. The floor that nothing unclickable looks clickable is X20. | web mob deck social email | NN | default |
| H9 | The action sits next to what it acts on. | Each button sits inside the group it acts on (S2 gap applies), never past an unrelated block. | web mob email | LX, AP | default |
| H10 | Small section labels (kickers) are short and all alike. | List every kicker in the piece: one style, one position on every page, slide or section, 1-3 words each. No bare numbers ("02") mixed in with worded labels, and no label that just repeats its heading. X9 still caps how many a web page carries. | all | JC, H | default |

## 3. Type (T)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| T1 | Two typefaces at most. | Count families in use: 2 or fewer. A third only as mono for data or code. | all | NN | default |
| T2 | Few text sizes. | Count distinct font sizes on one screen or slide: aim for 3, cap at 4 (legal fine print aside). | all | NN, H | default |
| T3 | Every size comes from one type scale. | Each size is base x ratio^n, ratio 1.2 to 1.618. Neighbouring steps differ by 1.2x or more. Base body: web 16-20px; a pitch deck 60px, which is 30pt in PowerPoint widescreen. | web mob deck social print | TB, RU, KW*, H | default |
| T4 | Text is never too small to read. | Web, mobile and email: nothing under 12px (house). iOS apps: nothing under 11pt, Apple's minimum for its text styles. Decks: nothing under 18pt, Microsoft's minimum for accessible slides, which is 36px at 1920x1080 in PowerPoint widescreen (13.333 in wide, so 1pt = 2px); Google Slides runs 1pt = 2.67px, so name the tool when you give pt. Print: nothing under 9pt, the 12px floor converted through P4 (house). For 1080x1920 frames, L7's 25% test is the floor. Comfortable body sizes are the T17 default. | all | AP, MS, H | floor |
| T5 | Body lines never run too long. | Measure at 1280px wide, or on the proof for decks and print: copy the 3 longest full body lines into a character counter, spaces included. None passes 80 (WCAG 1.4.8, Level AAA, written for readers with low vision or reading disabilities; Butterick allows up to 90). | web deck print email | W3, BT | floor |
| T6 | Lines never collide, and spacing can grow. | At 200% zoom, no descender touches an ascender on the line below in any block, headings included. Body text passes L8: at line height 1.5 nothing clips or overlaps. | web mob deck social print email | W3, BT | floor |
| T7 | Centre 3 lines at most, and count a centred stack as one block. | Count every centred line in one vertical stack (eyebrow, heading, subhead, body), buttons excluded: 3 or fewer. The stack shares one centre axis, so S4 counts it as one anchor. Inside cards, forms, modals, tables, pricing tiers and dashboards, centred text fails, except a single stat number or a button label. | all | BT, AP, H | default |
| T8 | No justified text on screens. | Web and email: zero justified blocks (WCAG 1.4.8). | web mob email | W3, BT | floor |
| T9 | All caps only for short labels. | All-caps runs under 48px stay under one line and carry 0.05-0.12em letter-spacing. Display caps follow T12. | all | BT | default |
| T10 | Bold and italic sparingly, never together. | No bold-italic runs. No full paragraph in bold. Max 3 weights per screen. | all | BT, H | default |
| T11 | Real punctuation. | Curly quotes and apostrophes, a real ellipsis, single spaces between sentences in all display copy. | all | BT, VG | default |
| T12 | Big display type gets tighter spacing. | Type 48px and up: letter-spacing 0 to -0.03em. All-caps display: 0 to +0.05em (house). A brand's own caps headline face is fine, one line per phrase. | web mob deck social print video | RU, H | default |
| T13 | Kerning stays on; display type gets checked by eye. | No `font-kerning: none`. Type 48px and up, logos and signs are checked at 200% for gaps in pairs like AV, To and LT, and fixed by hand. Justified print has hyphenation on and no rivers of white running down the block. | all | BT | default |
| T14 | No thin weights for small text. | No Thin, Light or Ultralight weight on text under 24px (under 18pt in print). | all | AP, RU, H | floor |
| T15 | Body line height sits in the house range. | Line height divided by font size. Screen body 1.5-1.6: 1.5 matches WCAG 1.4.8 (Level AAA) and the 1.6 cap is house. Print body 1.2-1.45. Headings 1.0-1.25. | web mob deck social print email | W3, BT, H | default |
| T16 | Body lines sit at 45-75 characters. | Set the web and email body container's max-width to 50-54ch: across the six fonts we measured, 54ch held 66-75 characters. Web and email body: the longest of T5's 3 lines is 45-75 (Bringhurst's range). Decks and print: 75 or fewer, with no lower limit. For a font we haven't measured, the counter decides. | web deck print email | BR*, BT, BY, MDN, H | default |
| T17 | Body text sits at a comfortable size. | Web and mobile body 16px or more (Butterick's best range on the web is 15-25px). Email body follows E3. Print body 10pt or more (Butterick's print range is 10-12pt). Deck at 1920x1080: body 48px or more, which is 24pt in PowerPoint widescreen, and a pitch deck aims for 30pt (T3). Reel captions 48px or more on 1080x1920 (house). | web mob email print deck video | BT, MS, KW*, H | default |
| T18 | Line breaks follow meaning. | Read every block of 2 or more lines on the real render, at desktop and phone width. Each line ends at a phrase or clause edge, never inside a phrase. No short-long-short ragged shape, no word or two left alone on the last line. A sentence that fits the full text width stays on one line; when it must wrap it breaks once at most, at a natural phrase (`text-wrap: balance` on headings, `pretty` on body, or hand breaks). For PDFs, check breaks on the exported file too. | all | JC, BT | default |

## 4. Spacing and alignment (S)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| S1 | Every gap comes from one spacing scale. | All margins, padding and gaps come from 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 (or the project's own token scale). Print uses the same steps in pt (P4). | web mob deck social print email | SF*, RU | default |
| S2 | Space between groups is clearly bigger than space inside them. | The gap between groups is at least 2x the gap inside a group. Pair what belongs: a heading with its image or text, a price with its button. The blur test shows those pairs as pairs. | all | NN, WT, RU, H | default |
| S3 | A heading belongs to the text under it. | Space above a heading is at least 2x the space below it. | all | NN, RU, H | default |
| S4 | One alignment anchor per group. | Draw vertical lines on the screenshot: each group's lines share 1 anchor (a distinct alignment edge or axis), and each section uses 2 anchors or fewer. A centred stack shares one centre axis, so it's one anchor; T7 limits how tall it gets. The columns of one S11 grid count as one anchor, so a centred heading over a row of 3 cards uses 2 and passes. Deliberate offsets are named in the spec. | all | BT, AP, RU, H | default |
| S5 | Start with too much white space. | Section padding 64px or more on desktop, 48px or more on mobile. Slide margins at least 5% of slide width. | web mob deck | RU, H | default |
| S6 | Body text doesn't stretch across wide screens. | At 1440px and wider, body lines stay within T5's 80 characters. Check ultra-wide by zooming out to 50%. | web | RU, VG, W3 | floor |
| S7 | Mixed sizes on one line share a baseline. | Text of two sizes side by side sits on one baseline, not centred to each other. | web mob deck social | RU | default |
| S8 | Nothing touches the phone's edge. | At 375px and 320px, every line of text and every control keeps at least 8px from the side of the screen; closer than that, rounded corners and phone cases clip it (house bound). Only full-bleed images and backgrounds reach the edge. | mob social | H | floor |
| S9 | Edges look aligned and curves nest. | At 200% zoom, icons and quote marks look aligned (nudge 1-2px). An inner radius is never bigger than its outer radius. | web mob deck social print | VG | default |
| S10 | Phone edges are respected. | With `viewport-fit=cover`, fixed and sticky bars pad by `env(safe-area-inset-*)`, combined with a normal margin through `max()`. On an iPhone, nothing sits under the home indicator or the notch. | mob | WK | floor |
| S11 | Content sits on a column grid. | Overlay a grid: 4 columns at 375px, 8 at tablet, 12 at desktop. Block edges land on column edges; any break is named in the spec. | web mob deck | H | default |
| S12 | Phone gutters are generous. | At 375px the side gutter is 16-24px. | mob social | H | default |
| S13 | Spacing follows meaning, and the same job gets the same gap. | Lines that belong together sit close (S2); a new thought gets a clear break. Measure the title-to-body gap on every page, slide or section of one type: it's tight (S3) and identical everywhere. Nothing crammed against an edge or another block, nothing overlapping (T6). Even gaps everywhere is X2. | all | JC, NN, H | default |

## 5. Colour and contrast (C)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| C1 | Text contrast passes AA. | Run a checker on every text and background pair: body 4.5:1 or more; large text (24px, or 18.5px bold) 3:1 or more. WCAG 1.4.3's exemptions apply here too: text that's part of a logo or brand name, text on an inactive (disabled) control, and text that's pure decoration or part of a photo with other things going on. So a client's wordmark keeps its own colours (B1), while a tagline or label set beside it still passes. | all | W3 | floor |
| C2 | Controls and meaningful graphics pass 3:1. | Input borders, focus rings, icons that carry meaning and chart lines hit 3:1 against their neighbours. 2.99 is a fail. | web mob deck social data email | W3 | floor |
| C3 | Small palette, small accent. | Tokens hold 4-6 named base colours. The accent stays small; C4 is its measurable check. | all | H | default |
| C4 | The accent has one job. | The accent colour appears on 2 kinds of element per screen at most (say, the primary button and one key word). | all | LX | default |
| C5 | No grey text on colour. | Text on a coloured surface uses a tint or shade of that hue, never a neutral grey. | all | RU | default |
| C6 | Colour is never the only signal. | Every state shown by colour also has a word or an icon. In charts, red against green is never the only difference (blue against orange works), and every colour scale has a labelled key. | web mob deck social data print email | W3, RU, VG, NN, DW | floor |
| C7 | Shades are set up front. | Each brand colour has a 9-10 step ramp in the tokens. Zero stray hex values inside components. | web mob deck | RU | default |
| C8 | Text on photos is measured where it's worst. | Measure contrast at the lightest spot under the text; it still passes C1. Use a directional scrim, never a black void. | all | RU, W3, DB | floor |
| C9 | Bright red means trouble. | Bright red or orange shows up only for errors, warnings, or because it's the brand's own colour. | web mob data email | NN | default |
| C10 | Dark mode gets its own palette. | Page surface is dark grey, not #000 (Material uses #121212). Brand colours are lightened or desaturated, every pair is measured again for C1 and C2, and raised panels are lighter than the page. | web mob email app | W3, MD2* | default |

## 6. Layout (L)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| L1 | Group with space first, then a tint, then a border. | No card inside a card. Cards only for items people act on one at a time. Every border earns its place. | web mob deck social email | RU, AP | default |
| L2 | Long pages have rhythm. | A page with 5 or more sections uses at least 3 different section layouts and isn't one tone top to bottom. | web | DB, H | default |
| L3 | One idea per slide or carousel frame. | Each slide or frame makes one point, with 30 words of body copy or fewer (house number). | deck social | H | default |
| L4 | Mobile gets its own design pass. | At 375px: no sideways scroll, nothing clipped, no text under T4's floor, targets per I1. At 320px nothing is lost; only data tables, maps and diagrams may scroll both ways. | mob | DB, W3 | floor |
| L5 | Text stays inside the platform's safe zone. | On 9:16, no text in the top 14%, the bottom 35% or the outer 6% each side. These numbers trace to one write-up, so confirm them in Meta's safe-zone overlay or the in-app preview and log the date. | video social | MT* | floor |
| L6 | Images keep their intended size and shape. | No upscaling blur at 2x and no stretched aspect ratio. | all | RU | floor |
| L7 | Social graphics read as thumbnails. | Shrink the graphic to 25%: the headline still reads. | social video | H | floor |
| L8 | Layouts survive bigger text spacing. | Apply line height 1.5, paragraph spacing 2x font size, letter spacing 0.12em, word spacing 0.16em: nothing clips or overlaps. No fixed-height text boxes. | web mob | W3 | floor |
| L9 | Every public page has a share image. | `og:image` at 1200 x 630 with key words and the logo away from the edges, checked in a link-preview tool. | web | MT* | default |
| L10 | Text width matches what it sits with. | Body text never squeezes into a skinny side column. A caption or text block beside or under a photo runs at least the photo's width, or the layout changes (text beside the photo, or full width under it). Check: no 1-2 sentence block breaks into 4 or more short lines, and body lines hold 35 characters or more (house) up to T5's cap. | all | JC, BT, H | default |
| L11 | No dead space. | On the real render, mark every empty zone: no empty right side or half, no unused gap between text and its image wider than the S2 gap between groups, no stray empty bands at the top or bottom. The blur test shows the weight spread across the page, not stacked on one side. Generous margins (S5) are fine; an unused zone the eye trips on isn't. | all | JC, H | default |
| L12 | Alignment fits the block, and layouts vary. | Centre big statements and short punchy blocks (T7's 3 lines); left-align longer reading text. A piece with 6 or more pages, slides or sections uses both centred and left-set layouts and more than one column pattern (L2), never one template married to every page. | all | JC, BT, H | default |

## 7. Interaction (I)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| I1 | Tap targets are big enough and have room. | 24x24 CSS px everywhere (WCAG 2.5.8, AA). On mobile and for primary actions: 44x44 minimum (Apple 44pt), and 48x48 in Android apps and wherever the layout allows (Android 48dp). About 12pt of space around bordered controls, 24pt around bare ones. A target under 24px passes only if a 24px circle centred on it overlaps no other target and no other undersized target's circle. | web mob email app | W3, AP, AD, VG | floor |
| I2 | Focus is always visible. | Tab through the page: every control shows a ring 2px or thicker with 3:1 contrast against the colours next to it (WCAG 1.4.11) and against the same pixels when unfocused (WCAG 2.4.13, Level AAA), and no sticky header, cookie bar or chat bubble fully covers the focused element (`scroll-padding-top` matches the header). | web mob | W3, VG | floor |
| I15 | Everything works by keyboard, and focus never gets stuck. | Put the mouse away: every link, button, field, menu, carousel and dialog works with Tab, Shift+Tab, Enter, Space, the arrow keys and Esc, with no timing needed (WCAG 2.1.1). Wherever focus can go in, it can come back out by keyboard: a modal, embed or video player never traps it (WCAG 2.1.2). In a native app, the same holds with a hardware keyboard (iOS Full Keyboard Access, Android keyboard navigation). | web mob app | W3, AP, AD | floor |
| I16 | Screen readers get the whole page. | Run axe-core on every page template: zero findings rated serious or critical. Then walk the page with VoiceOver (Safari) and NVDA (Windows) and confirm each item. Headings are real headings and the page has header, nav, main and footer landmarks (WCAG 1.3.1; one h1 and no skipped heading levels are house). A "Skip to content" link is the first Tab stop (2.4.1). The page title says what the page is (2.4.2), and `lang` is set on the html element (3.1.1). Every control announces its name, its role and its state, such as expanded, checked, selected or pressed (4.1.2). Every field announces its label, and its error and help text are tied to it in code (1.3.1, 4.1.2, I8). Status messages such as "Saved" or "3 results" are announced without moving focus (4.1.3). When a modal or menu closes, focus goes back to the control that opened it (2.4.3, the APG dialog pattern). In a native app: Accessibility Inspector (iOS) and Accessibility Scanner (Android) report no missing labels, and a VoiceOver and TalkBack walk reaches every element, reads each one's label, role and state, and reads alerts aloud. | web mob app | W3, AG, AX, AP, AD | floor |
| I3 | States are louder than rest. | Hover, focus and pressed each differ from rest by at least Material's state layers: an 8% overlay for hover, 10% for focus and pressed (the M3 tokens as generated into Flutter: 0.08, 0.10, 0.10). A busy button keeps its label and adds a spinner. Focus visibility itself is I2. | web mob | MD3, VG | default |
| I4 | The page answers fast. | The pressed state shows within 100ms. From 1 s, show it's working (F3). Speed limits live in G6 (floor) and G13 (target). | web mob | NN, VG | floor |
| I5 | Follow conventions people already know. | Logo top-left links home, nav sits at the top, links look like links, search and cart sit where people expect. | web mob | LX | default |
| I6 | Inputs have real labels. | Every field has a visible label, not a placeholder alone. Mobile input text is 16px or more. | web mob | VG, NN | floor |
| I7 | Motion never janks the page or ignores reduced motion. | With reduced motion switched on, every animation becomes still or a short fade. Nothing animates a property that changes layout (width, height, top, left, margin, padding), and a performance trace of each animation shows no layout work frame after frame. | web mob video | W3, VG | floor |
| I8 | Errors help people fix things. | Each error sits next to its field, says what went wrong in plain words and how to fix it. The first error gets focus. | web mob | NN, VG | floor |
| I9 | Destructive actions can be undone. | Delete, cancel and send either ask first or offer undo. | web mob | NN, VG | floor |
| I10 | Never lock people out. | Zoom and paste are never disabled. | web mob | VG | floor |
| I11 | Anything you drag also works with a tap. | Sliders, carousels, reorder lists and maps also have buttons or arrows that need no dragging. | web mob | W3 | floor |
| I12 | Moving things can be paused. | Any carousel, ticker or background video that starts on its own and runs past 5 seconds next to other content has a visible pause or stop. | web mob | W3 | floor |
| I13 | Hover pop-ups behave. | Tooltips and menus that open on hover or focus close with Esc, can be hovered themselves, and stay until the pointer or focus leaves. Nothing needed is hover-only, since phones have no hover. | web mob | W3, DB | floor |
| I14 | Animate transform and opacity only. | Every animated property is transform or opacity. No `transition: all`. | web mob video | VG | default |

## 8. Forms and states (F)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| F1 | Every state exists and works. | In the build, work through every state of each interactive part and data view. Interaction: rest, hover, focus, pressed, plus selected and disabled where used, including the ones that stack (focused and hovered, selected and focused). Validation: neutral, valid, invalid with its I8 error. Data: loading, empty, error, success. Each one shows and does what it should, and impossible combinations (disabled and pressed; loading and success) can't happen. | web mob data | MD3, NN | floor |
| F2 | Empty states say what goes here and how to fill it. | Every list, table and dashboard card has a designed empty state: one line on why it's empty and one link or button to the first step. | web mob data | NN, RU | floor |
| F3 | Loading matches the wait. | Under 1 s: show nothing. From 1 s to 10 s: a skeleton for a whole page, a spinner for one module. Over 10 s or any upload: a progress bar with an estimate and a cancel. NN leaves 1-2 s open; starting at 1 s, where NN says the flow of thought breaks, is our call. | web mob data | NN, H | floor |
| F4 | Success is confirmed. | After a submit, the person sees what happened and what comes next (a message on the page or a confirmation page with any reference number). The form never just resets. | web mob email | NN | floor |
| F5 | Forms are one column. | One field per line. Only parts of one thing share a line (first and last name; city, province and postal code; card expiry and CVC), 3 at most. | web mob | BY | default |
| F6 | The submit button stays on. | No greyed-out submit. On click, missing fields get I8 errors. While sending, a second click does nothing. | web mob | GV | floor |
| F7 | Fields tell the browser what they are. | Name, email, phone and address fields carry `autocomplete` values and the right `type` (email, tel), so phones show the right keyboard and fill them in. | web mob | W3 | floor |
| F8 | Never ask twice. | Anything entered earlier in the same flow is filled in or offered to pick. | web mob | W3 | floor |
| F9 | No memory test to log in. | No puzzle CAPTCHA or recall test without another way through. Password managers and paste work (I10). | web mob | W3 | floor |
| F10 | Help sits in the same place on every page. | Contact details, phone, chat and FAQ links keep the same order relative to the page across the site. | web mob | W3 | floor |
| F11 | Every state is written down and drawn. | The spec holds a state table in up to three parallel regions (interaction, validation, data), since one state from each can be true at once. Each region lists what triggers each move and where it can go next, and says which interaction states stack. Each state, and each combination people will see together (focused and hovered, selected and focused, invalid and focused), has a drawn frame in the design file before the build. | web mob data | SX, MD3, H | default |

## 9. Words in the interface (U)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| U1 | Buttons say what happens. | Every button names its action in sentence case ("Book a repair", "Save and continue"). Zero "Submit", "Click here" or a lone "OK". | web mob email | GV | default |
| U2 | Links make sense on their own. | List every link's text: each one says where it goes. No bare "Read more" or "Learn more". | web mob email | W3 | floor |
| U3 | What you see is what it's called. | A button, link or form field with visible text or a visible label has an accessible name that contains that text (WCAG 2.5.3). Each field's visible label is tied to it in code (`<label for>` or `aria-labelledby`), so a screen reader says it when the field gets focus; a placeholder never stands in for it (I6). Icon-only buttons have a name that says the purpose ("Share", never "Share button"). | web mob app | W3, AD | floor |
| U4 | Interface words pass the house writing rules. | Run Vale on the page copy and paste the result line (the humanizer skill). | all | H | default |

## 10. Motion and timing (M)
The paid-build motion layer (scroll reveals, hover set, smooth scroll) is a build choice, not a law. This is the design bar every motion meets.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| M1 | Durations come from one scale. | Every duration is a Material token: 50 to 600ms in 50ms steps, then 700, 800, 900, 1000. House mapping: hovers and toggles 100-200, panels and reveals 250-400, full-screen moves 450-600. Nothing over 1000ms except an ambient loop. | web mob video | MD3, H | default |
| M2 | Easing follows direction. | Arriving things slow down at the end: `cubic-bezier(0.05, 0.7, 0.1, 1)`. Leaving things speed up: `cubic-bezier(0.3, 0, 0.8, 0.15)`. Moves within the screen: `cubic-bezier(0.2, 0, 0, 1)`. Linear only for opacity loops and progress bars. | web mob video | MD3 | default |
| M3 | Flashes stay under WCAG's thresholds. | Nothing flashes more than 3 times in any 1 second, unless the flashing part is small: together it covers no more than 25% of any 10-degree field of view. WCAG estimates that field as a 341x256px rectangle on a 1024x768 screen (a third of the width by a third of the height), so the flashing area stays under a quarter of it, about 21,800 square px (say 170x128). For 9:16 video, take the same thirds of the frame, 360x640 on 1080x1920, so about 180x320 (house scaling). A flash is a pair of opposite brightness changes of 10% or more where the darker frame is below 0.80 relative luminance; any flash into or out of saturated red counts too. Scrub frame by frame. | web mob video wide | W3, H | floor |
| M4 | Video and audio work for people who can't hear or can't see. | Every video with speech has captions, burned in or as a track: embedded on a site, posted to social (reels, Shorts, TikTok, feed video, YouTube) or run as an ad. People watching with the sound off, or who can't hear, get nothing without them. When the picture shows something the speech doesn't say (on-screen text, a demo, a score), the video has audio description (WCAG 1.2.5, AA): the voiceover says it, or a described version sits beside the video. Where a platform can't carry a second version (feeds, ads), the post text or a linked transcript describes it; that meets WCAG 1.2.3 (Level A), though not 1.2.5. Any audio that plays on its own for more than 3 seconds can be paused or stopped, or turned down apart from the system volume (WCAG 1.4.2). | web mob video wide social ad | W3, H | floor |
| M5 | Motion moves in an order. | The spec writes the sequence: what moves first (the thing the person touched, or the main message), then the rest. Only moves of 400ms or less get staggered. They step 30-50ms apart, the stagger stops after 5 items, and the rest start with the fifth, so the last move starts by 200ms and ends by 600ms (house). Full-screen moves (450-600ms in M1) run as one piece, never staggered. Everything in one transition shares one direction along one axis, Material's shared-axis pattern, and nothing crosses it. The whole sequence ends within 600ms, the top of M1's full-screen range. | web mob video | MD3, H | default |

## 11. Imagery and speed (G)
Art direction starts with the A4 brief. G1-G3 and G9-G12 check the pictures; G4-G8 and G13 check how they load.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| G1 | Any image that might be AI gets checked at 200%. | Five kinds of artefact: anatomy (hands, teeth, eyes), style (plastic skin, too-perfect light), function (garbled text on signs and clothing, tools held the wrong way, impossible gear), physics (shadows and reflections disagree), culture (wrong logos or dress). One hit fails. Never use AI images posing as the client's own business. | all | AR, DB | floor |
| G2 | Images carry real descriptions. | Every image that means something has alt text saying its purpose in context. Decorative images have empty alt. | web mob email | W3, AD | floor |
| G3 | No important words baked into images. | Headlines, prices, dates and buttons are live text on web and email. A social graphic reused on the site gets its words as real text. | web mob email | W3, MC | floor |
| G4 | Images reserve their space. | Every img, video and embed has width and height (or `aspect-ratio`), so nothing jumps under a finger. Layout shift is scored in G6 and G13. | web mob | WD, LH | floor |
| G5 | The hero image loads first. | The LCP image never has `loading="lazy"`; images below the fold do. | web mob | WD, LH | default |
| G6 | Speed never drops to poor. | At p75 in field data, mobile measured on its own: LCP 4 s or less, INP 500ms or less, CLS 0.25 or less (Google's line for poor). Before launch, the lab run: TBT 600ms or less (Lighthouse's red line). | web mob | WD, LH | floor |
| G7 | Phones get phone-sized images. | At 375px wide and 3x density, the hero downloads at about 1125px wide, not a desktop file. Use `astro:assets` or `srcset`. | mob | H, DB | default |
| G8 | Font loading doesn't move the page. | Swapping in the web font adds zero layout shift in a throttled trace (tune the fallback metrics). | web mob | WD | default |
| G9 | Photos don't pass off strangers as the client. | Every photo of people or a place is the client's own (their people, place, product or customers), or isn't presented as theirs. A stock model standing in for their coach, staff or customer fails. | all | DB, H | floor |
| G10 | Subjects are caught doing the thing. | Real moments and action lead. Posed-to-camera shots appear only as marked portraits (coach bios, team photos). An image that's only decoration goes; people skip those. | all | NW, NN | default |
| G11 | Crops leave room and lead into the page. | Heroes keep clear space on the text side, so the C8 scrim sits over background and never over a face. Subjects face or move into the page. No crop lands on a joint (wrist, knee, ankle) or right at the chin. | web mob deck social print video email | NW, H | default |
| G12 | Shot distance varies. | A page, deck or carousel with 4 or more photos mixes wide (the place), medium (people at work) and close (detail) shots, with no more than 2 in a row at one distance. | web mob deck social | H | default |
| G14 | The crop holds the whole subject. | The photo is centred on its subject and shows all of it: the whole group, their feet, the sign. Sky, ceiling or empty ground take no more than a third of the frame (house). Text over a photo passes C8. Internal, read-aloud and projected pieces carry no photo credits; a public piece credits only where the licence asks. | all | JC, NW, H | default |
| G13 | Speed is good. | At p75 in field data: LCP 2.5 s, INP 200ms, CLS 0.1. Before launch, TBT under 200ms in the lab run. | web mob | WD, LH | default |

## 12. Brand marks and icons (B)
B1-B4, B9, B10 and B11 cover using a client's mark. B5-B8 apply when we design or refresh one.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| B1 | The logo comes from the client's own files, untouched. | Aspect ratio matches the source file. No recolour, outline, shadow or glow. Clear space and minimum size follow the client's brand guide (B2 when there's no guide). C1 exempts text in a logo (WCAG 1.4.3), so the wordmark's colours stay as supplied; where it would vanish on its background, use the client's own reversed or one-colour version, or a plate (E5). | all | W3, H | default |
| B2 | The logo has room, works small and works in one colour. | A one-colour version exists in all white and all black. With no brand guide, clear space equals the logo's cap height, and the logo reads at 24px tall on screen and 12mm in print. | all | PR, H | default |
| B3 | The favicon is square and reads in a tab. | Square (1:1) and at least 8x8px, which Google requires before it shows a favicon in search. At 16px in a browser tab, on light and dark tab bars, the mark still reads. | web | GS | floor |
| B4 | Icons render at their native size. | Icons sit at their set's drawn sizes (say 20 or 24px), never scaled to odd sizes like 17px. Stroke weight sits close to the weight of the text beside it. Icon-only buttons follow U3. | web mob deck social | H | default |
| B5 | A new mark is judged on how well it identifies. | Score it on distinctiveness and simplicity. It doesn't need to picture the product: category clip art (a ball, a dumbbell, a swoosh, a roofline) as the whole mark fails unless A1's idea calls for it. | all | PR, HV* | default |
| B6 | A new mark reads small, in one colour and as a silhouette. | Fill the mark solid black and shrink it to 16px (favicon size) and 24px: the outline alone still tells it apart from every logo in the B7 grid, and no counter or gap closes up. Then check the all-white and all-black versions at the same sizes (B2). | all | PR, H | default |
| B7 | A new mark stands apart in its category. | Put it in a grid with 8 or more logos from the same trade and region: it's picked out at a glance and shares no main shape with any of them. | all | EB, HV*, H | default |
| B8 | The identity ships as a system. | Before first use, one guide page holds the lockups (horizontal, stacked, symbol only), clear space, minimum sizes, one-colour and reversed versions, colour values for screen and print, and the typefaces. | all | PR, H | default |
| B9 | The favicon is its own small drawing. | The source file is larger than 48x48px (Google's recommendation) and uses the symbol or an initial instead of the full wordmark. | web | GS | default |
| B10 | Every brand mark is whole and sharp. | Use the official file (vector, or 2x the shown size or more). Zoom to 200% on every instance, footers and covers included: nothing clipped, cropped by its box or blurred. One clipped mark fails the hand-off. | all | JC, L6 | floor |
| B11 | Marks keep their own colours and stand clean. | Each mark shows in its brand colours, not greyed or tinted, unless the brand guide gives a one-colour version for that background (B1). Marks set side by side get clear space, never decorative divider lines between them. | all | JC, H | default |

## 13. Dashboards, data and numbers (N)
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| N1 | Numbers line up. | Tables, stat tiles, scoreboards, timers and price columns use `font-variant-numeric: tabular-nums`. Number columns and their headers are right-aligned; text columns are left-aligned. | web mob data deck print | MDN, MD2* | default |
| N2 | Charts don't distort amounts. | Every bar and column chart's axis starts at 0. A line chart may start higher when the change is the point, with the axis labelled. No 3D effects on any chart. | data deck social | DW*, FW | floor |
| N3 | Colour shows groups and highlights; amounts get length or position. | Bars and lines show amounts by length or position, with one or two colours standing out and the rest receding. Heatmaps and choropleth maps may show amounts in colour: one sequential scale, light for low and dark for high (a diverging scale when values run negative to positive). Colour-blind safety and the key are C6. | data deck social | NN, DW | default |
| N4 | A dashboard answers its question at a glance. | One task per dashboard. Key numbers fit one screen at 1440x900 (house). Every chart title says what it shows, the unit and the period. A pie or donut only for 2 or 3 parts of one whole, labelled directly (house; Few prefers bars for any part of a whole); otherwise sorted bars (N9). | data | NN, FW, H | default |
| N5 | Dates can't be misread. | Anything a person reads spells the month: "Sat, Apr 4, 2026" or "April 4, 2026". No 04/05/26. ISO 2026-04-04 only in file names and data. Bare `new Intl.DateTimeFormat('en-CA')` prints 2026-04-04, so always pass an option: `new Intl.DateTimeFormat('en-CA', { dateStyle: 'long' })` gives April 4, 2026, and `{ weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' }` gives Sat, Apr 4, 2026 (tested in Node 24). | all | W3I, MDN, H | floor |
| N6 | Times say where. | Event times show the time zone (PT) whenever anyone could be outside it. One clock style per project, so 7:00 never sits next to 19:00. | all | H | floor |
| N7 | Prices say which dollar and include every fee. | Prices show CAD or USD when the audience could cross the border. The first price shown includes every mandatory fee except tax. | web mob social email deck | CB*, FTC | floor |
| N8 | Label the data directly. | Lines and bars carry their own labels, at the line end or beside the bar. A legend only when direct labels would collide, which usually means more than 4 series (house). | data deck social print | FW | default |
| N9 | Sort bars by value. | Largest first to stress the top, smallest first to stress the bottom, unless the categories have their own order: time, age group, rank. | data deck social print | FW | default |
| N10 | Gridlines are faint or gone. | Gridlines appear only when readers need exact values or small differences. When shown, they're lighter and thinner than every data mark, and axes are muted next to the data. C2's 3:1 covers the data marks; gridlines are exempt. | data deck social print | FW, TF* | default |
| N11 | The chart says its point. | The title states the finding as a sentence (D1), and the key data point carries a short note on the chart itself. | data deck social | H | default |

## 14. Email (E)
Also run: H2, C1, I1, U1, U2, G2, G3, F4.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| E1 | Emails fit a phone. | Open at 320px wide and in a phone mail app: no sideways scroll, and no text scaled down below E3's 14px. | email | W3, H | floor |
| E2 | Emails read with images off. | View with images off: the message, the offer and the button still read. Buttons are HTML, not pictures. Every image has alt text. | email | MC, W3 | floor |
| E3 | Email text is big enough. | Body 14px or larger. Buttons 44px tall. | email | LT*, AP | floor |
| E4 | Fonts have a safe fallback. | Every web font falls back to a named cross-platform font (Arial, Verdana, Georgia) picked to match the brand's look. | email | MC | default |
| E5 | Logos survive dark mode. | Check in Apple Mail dark and the Gmail app dark: no dark logo vanishing on a dark ground; use a light version or a plate. | email | H | floor |
| E6 | Emails are narrow. | Content width about 600px (Mailchimp's range is 600-800 max). One column at phone width (house). | email | MC, H | default |

## 15. Print and signs (P)
Also run: T4, T5, T6, T15, T16, T17, C1, C6. Prepress (bleed, CMYK, resolution, embedded fonts, the printer's spec)
belongs to whoever does print production with your printer.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| P1 | Sign lettering is sized from the farthest reader. | Capital height in inches is at least the farthest viewing distance in feet divided by the legibility index for the sign's lighting, letter style and colours (USSC Table 4); add 15% for all caps. With no matching row, start from USSC's average of 30, which USSC warns may fall short for a specific sign. In busy settings USSC multiplies the index by 0.83, or 0.67 when it's very busy. Worked at 30: a shop sign read from 90 ft needs 3 in capitals (3.45 in if all caps); a wall chart read from 6 ft needs 0.2 in, about 20-22pt type. | print | US | floor |
| P2 | Signs need empty space. | Copy (all type and logos) covers 40% of the sign face or less, leaving at least 60% open. | print | US | floor |
| P3 | Handouts survive a photocopier. | Print a greyscale proof: every colour-coded meaning still reads (C6) and text still passes 4.5:1 in grey. | print | H | floor |
| P5 | Client photos pass intake before the build. | Before layout, check each photo at the widest size it will print: 150 ppi or more at drawn size (house, the point a still goes soft on a home or club printer, L6), and look at every frame for burned-in overlays (corner tags, timestamps, video controls). A photo that fails goes back to the client as a request for a cleaner or bigger frame, at the start, not in the last round. | print doc deck | H | floor |
| P4 | Print is set in print units. | Type in pt; sizes and margins in mm or pt; never px. Converting a screen token: 1px = 0.75pt, since CSS sets 96px and 72pt to the inch. Spacing uses S1's steps in pt. | print | H | default |

## 16. Social graphics and 9:16 video (V)
Also run: L3, L5, L7, C8, T4, T17, M3.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| V1 | Feed posts survive the grid crop. | Portrait posts are 4:5 at 1080x1350. The profile grid shows a centred 3:4 crop, so the headline, faces and logo sit inside it. Reel cover text sits inside the centred 3:4 area. Confirm in the app's preview. | social video | IG* | floor |
| V2 | Carousel frames share one template. | Overlay frames 1 to N: headline, body and logo land at the same positions. Frame 1 passes L7 on its own. | social | H | default |
| V3 | Captions are readable in time. | 42 characters a line at most, 2 lines at most. Characters divided by seconds on screen: 20 or fewer, 17 or fewer for kids' audiences. Break lines after punctuation or before "and", "but", "to"; never split a first and last name. | video wide | NF | floor |

## 17. Decks and one-pagers (D)
Also run: T4 and T17 (sizes in px at 1920x1080), L3, S5, H2, A3.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| D1 | Slide titles sit in one spot and state the point. | Overlay the slides: titles share one position. Each title is a sentence that makes the claim ("Registrations doubled after the new page"). A bare topic ("Registrations") fails. | deck | H | default |
| D2 | Each slide has one reading path. | Number the elements in the order they should be read: title, then the main number or visual, then support. The blur test (H1) and the size order (H5) agree with that numbering, and slides of the same type keep the same order. | deck print | NN, H | default |
| D3 | One message per slide. | Read only the title (D1): everything on the slide supports it. Anything that doesn't moves to its own slide, the appendix or the speaker notes. On a one-pager, each block carries one message under its own heading. | deck print | H | default |
| D4 | Every data slide names its source. | Any slide or one-pager block with a number, chart or quote carries a source line (who, what, when, and n where it applies) in small type in the same spot every time. No source, no number. | deck print social | H | floor |
| D5 | Fewer pages when nothing key is lost. | Before hand-off, look for thin pages, slides or site sections (one short line, or a repeat of a neighbour) and merge them, using the full width (L10, L11) before cutting any words. Check against the source that no key line was lost (humanizer rules 3.1). | deck doc print web | JC, H | default |

## 18. The AI tells (X)
Floor tells block the hand-off like any floor. Default tells can bend for A1 with a reason; bends of X6, X14 and X18
also need the A6 judge's yes. An AI frontend prompt skill,
the Krebs AI-pattern audit and a Fountain Institute post first pointed at these patterns. They don't count as evidence,
so every number below is a house call unless another source is named.
| ID | Tell | Fix and check | Src | Kind |
|---|---|---|---|---|
| X1 | Centred multi-line text | Left-align per T7. Check: T7's stack count passes. | BT, H | default |
| X2 | Even spacing everywhere, no hierarchy | Apply S2 and S3. Check: the blur test shows clear groups and one focal point. | NN | default |
| X3 | Too many sizes and weights | Apply T2, T3, T10. Check: 4 sizes and 3 weights per screen at most. | NN, H | default |
| X4 | Washed-out contrast, grey body text in dark mode | Apply C1 and C10. Check: measured with a tool, never judged by eye. | W3 | floor |
| X5 | Gradient fog: purple or indigo gradients, gradient text, gradient washes | Solid brand colours. Check: 1 decorative gradient per page at most, and only if the brand has one. A scrim behind text on a photo (C8) does a job and doesn't count. | H | default |
| X6 | Card soup: rows of identical icon-topped cards, cards in cards | Apply L1. Check: no card in a card; a row of 3 or more identical cards only for truly parallel, actionable items. | RU, H | default |
| X7 | Emoji as icons | One icon set, one stroke weight, each icon paired with a word (B4). Check: zero emoji in nav, buttons, headings, feature lists. | H | default |
| X8 | Coloured glows, soft grey shadow on everything | Shadow only shows elevation. Check: 2 shadow levels per page at most, zero coloured glows. | RU, H | default |
| X9 | Spaced-out ALL CAPS eyebrow above every heading | Check: 1 eyebrow per page at most, and it says something the heading doesn't. | H | default |
| X10 | Pill badge above the hero headline | Check: none, unless it's a real, current announcement. | H | default |
| X11 | Coloured bars on card tops or left edges, rainbow side tabs | Check: none. Colour follows C4. | H | default |
| X12 | Numbered 1-2-3 steps that aren't a real sequence | Check: numbers appear only where order truly matters. | H | default |
| X13 | Stat banner of big numbers with small labels | Check: every number is real, sourced and dated (D4). | H | floor |
| X14 | Default fonts: Inter, Roboto, Arial or system as the brand voice; Space Grotesk, Instrument Serif, Geist as "designer" picks | Type comes from the client's brand world (A1). Check: the pairing is named with its reason. | H | default |
| X15 | Glassmorphism, frosted panels | Check: none unless the brand already uses it. | H | default |
| X16 | Status dots that mean nothing | Check: every dot maps to a real state and has a text label (C6). | W3, H | floor |
| X17 | A highlighted word in every headline, often a serif italic inside a sans headline | Check: at most one highlighted word per page (picked out by colour or weight), and only a meaning word such as a year, the service or the place, never filler like "and" or "the". Never an italic serif by reflex. | DB, H | default |
| X18 | The newer AI defaults: cream page with serif and terracotta; near-black with one acid-green or vermilion accent; newspaper hairlines with zero radius | Check: used only when the client's own brand leads there, with the reason written down. | H | default |
| X19 | Fake urgency and hidden costs: countdown timers, "only 3 spots left", fees that appear at checkout | Check: every deadline and limit is true and dated; the first price includes mandatory fees (N7). Rams: honest design doesn't make a product seem more valuable than it is. | FTC, CB*, VT | floor |
| X20 | Things that look clickable and aren't: link colour, button shapes, hover lifts or pointer cursors on things that don't click | Check: nothing that doesn't click uses the link colour or a button shape, and only clickable things react to hover. People tap these and nothing happens. | NN | floor |

## 19. 16:9 video and thumbnails (W)
Also run: C8, M3, V3, T4. Shorts thumbnails are 9:16 and follow section 16.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| W1 | Text and action stay inside the 16:9 safe areas. | Captions, titles and logos sit inside the graphics-safe area, 5% in from every edge (96px at the sides and 54px top and bottom on 1920x1080). Essential action sits inside the action-safe area, 3.5% in (67px and 38px). Then play it in the YouTube player with controls showing: nothing that matters sits under them. | wide | ER | floor |
| W2 | Thumbnails meet YouTube's upload spec. | 16:9, at least 640px wide (YouTube recommends 3840x2160), JPG or PNG, under 2MB when uploaded from a phone (50MB from a desktop). | thumb | YT | floor |
| W3 | Thumbnails read at list size. | Shrink to 160px wide (house test size): the words and the main face still read. | thumb | H | floor |
| W4 | The length badge corner stays clear. | No words, face or logo in the bottom-right corner, where YouTube lays the video length over the thumbnail. Keep the last 20% of the width and 15% of the height clear (house estimate) and confirm in YouTube's preview. | thumb | H | floor |
| W5 | Thumbnails say little. | 4 words or fewer on the image (house), adding to the title instead of repeating it. One face or one subject, shown big. | thumb | H | default |

## 20. Podcast art and circle crops (K)
Also run: C1, T4, B1, G9.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| K1 | Podcast art meets Apple's spec. | Square, 3000x3000px (Apple takes 1400x1400 to 3000x3000 and prefers the largest), PNG or JPG, with no transparency and no alpha channel. | podcast | PC | floor |
| K2 | Podcast art reads at app size. | Shrink to 60px wide (house test size): the show title still reads, since Apple asks for it to stay legible and recognisable at scale. Text and logos sit inside the art safe area in Apple's Show Cover template, clear of the play button and labels. | podcast | PC, H | floor |
| K3 | Nothing that matters is cut by the circle. | Avatars and highlight covers show as a circle cut from the middle of a square. Lay a circle mask over the art: every word, face and logo sits inside it. A square logo fits whole only at 70% of the circle's width or less, because its corners touch the circle at 70.7%; a round mark can run larger. | circle | H | floor |
| K4 | Circle art reads at feed size. | Shrink the circle to 40px wide (house test size): the mark or initial still reads. | circle | H | floor |
| K5 | Highlight covers match as a set. | One background treatment, one icon set at one stroke weight (B4), and each icon centred in the circle. | circle | H | default |

## 21. Multi-page documents (R)
Proposals, invoices, quotes, reports and anything longer than one page. Also run: T4, T5, T6, T15, T17, P3, P4, N1, N5,
N7, D4.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| R1 | Every page has a number. | Every page after the first carries a page number. Invoices, quotes and proposals print "Page 2 of 5", so a missing page shows (house). | doc | H | floor |
| R2 | Pages carry a running head or foot. | Every page after the first names the document and the client in its head or foot, in the same spot and style each time. | doc | H | default |
| R3 | No stranded lines. | Fix any widow (a paragraph's last line alone at the top of a page) or orphan (its first line alone at the bottom) that shows on the proof. Butterick fixes them only when they cause a visible problem, since a gap at the foot of a page can look worse. A heading never sits last on a page, and an invoice total stays on the page with at least its last two line items (both house). In CSS print, set `orphans` and `widows` and put `break-after: avoid` on headings. | doc | BT, MDN, H | default |
| R4 | Tables survive a page break. | Print a proof. A table that runs onto the next page repeats its header row there, and no row splits across the break (in CSS, `thead` set as a table header group and `break-inside: avoid` on rows). | doc | MDN, H | floor |

## 22. Native apps (Y)
Also run: I1, I15, I16, T4, C1, C10, F1, U3.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| Y1 | Content stays inside the safe area. | On iPhone and iPad, text and controls sit inside the safe area, which Apple says keeps system UI and hardware such as the Dynamic Island from covering them; only backgrounds run past it. On Android, apps that target SDK 35 are drawn edge to edge, so tappable views pad by the system-bar and display-cutout insets and swipeable views stay out of the system gesture areas. Check on a notched device or simulator, in portrait and landscape, with gesture and 3-button navigation. | app | AP, AD | floor |
| Y2 | Text grows with the person's setting. | iOS text uses Dynamic Type text styles, or a custom font that behaves the same; Android text and line heights are set in sp. Test at the largest accessibility size on iOS and at 200% font size on Android 14 and later: nothing is cut off or overlaps, rows grow, side-by-side items stack, and the main content stays at the top. Apple's Layout guidance (Adaptability) warns that apps that don't respond to the text-size setting "can be difficult or impossible to use" for people who rely on it. | app | AP, AD | floor |
| Y3 | Use the platform's own patterns. | Top-level sections sit in the platform's bottom bar (iOS tab bar, Material navigation bar) with 3-5 destinations, back works the platform's way (iOS edge swipe, Android system back), and pickers, share sheets and alerts are the platform's own (house). | app | AP, MD3, H | default |

## 23. Paid ads (Q)
Also run: L5, L7, C1, T4, N7, X19, M4. Ad specs change often: build to the platform's spec page on the day, and log
its URL and the date.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| Q1 | Ads meet the placement's spec. | Meta feed: 1:1 or 4:5 at 1080px wide. Meta Stories and Reels: 9:16 at 1080x1920. Google responsive display: a square 1:1 image (300x300 minimum) and a landscape 1.91:1 image (600x314 minimum), each 5120KB or less. | ad | MT*, GA | floor |
| Q2 | Ad text stays where it can be read. | Stories and Reels ads keep text and logos inside L5's zone (top 14%, bottom 35%, 6% each side), checked with the safe zone overlay in Ads Manager. Google display images: Google advises against text over the image, since it can be unreadable at small ad sizes, and caps it at 20% of the image. The subject and any text sit inside the middle 90% of the width, since Google may crop up to 5% from each side horizontally. | ad | MT*, GA | floor |
| Q3 | One ad, one message. | The image, or the first 3 seconds of a video, carries one offer in 7 words or fewer, the brand shows in that same window, and the button says what happens (U1). All house numbers. | ad | H | default |

## 24. Merch and apparel (J)
Also run: B1, B2, B6, T14. Every number here is house: the printer's spec sheet wins wherever it says otherwise.
| ID | Rule | Check | For | Src | Kind |
|---|---|---|---|---|---|
| J1 | Art fits the print area. | Art sits inside the printer's print area for that garment and size (an adult tee front is often about 12x14 in, or 30x35 cm), at least 0.5 in (13mm) from seams, collars, pockets and zips. Art is vector, or 300 ppi at full print size. | merch | H | floor |
| J2 | Lines and text survive the print method. | Screen print: no line under 1pt (0.35mm), or 1.5pt (0.5mm) where it's knocked out of a solid ink, and no text under 8pt. Embroidery: text at least 0.25 in (6mm) tall, no line under 1mm, no gradients. Check the printer's proof at full size. | merch | H | floor |
| J3 | Screen-print art uses few inks. | 1-3 spot colours, since each ink is a screen and a cost, named as Pantone spot colours. The design still works in one ink on a dark garment and on a light one. | merch | H | default |

## When rules collide
1. Floors beat everything, the client's brand and the A1 idea included. A floor's own exemptions are part of it: C1
   exempts text in a logo (WCAG 1.4.3), so a client's wordmark keeps its colours under B1 and nothing is bent.
2. Then the client's own brand assets: their colours, logo and typeface.
3. Then the A1 idea: it may bend any default, with the reason written in the bends list. A bend of A2, A5, X6, X14, X18
   or L2 also needs the A6 judge to accept it.
4. Then the defaults in this file.
5. Still unsure? Take something away. Dieter Rams' tenth principle: good design is as little design as possible. This
   tiebreak is a default too, so a maximal idea can bend it with a reason.

Not covered here: print prepress (section 15) and a full site motion layer. Change a number in this file only with
a source, and note why.
