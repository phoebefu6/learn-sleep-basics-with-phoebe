# Agent brief - shared by every fan-out page of learn-sleep-basics-with-phoebe

You are writing ONE static HTML session page. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and stop.** Write the file, return its path and one
line of coverage, plus a short "corrections" list if you found anything in this brief or the map
that looked wrong. No HTML in your reply. Do not spawn sub-agents. Do not open a browser.

## Read first, in this order

1. The template page. Copy its structure, classes, SVG grammar and quiz markup EXACTLY, including
   4 options per quiz question:
   `/Users/phoebe/learn-sleep-basics-with-phoebe/courses/01-what-a-night-is-made-of.html`
   For rhythm you may also read `/Users/phoebe/learn-sleep-basics-with-phoebe/courses/04-the-caffeine-and-light-bench.html`.
2. The source map: every verified number, its evidence tier, per-session coverage, the seams, the
   bench canon and the citations appendix. Use ONLY its numbers; never invent a statistic; if a fact
   is missing, teach the uncertainty.
   `/Users/phoebe/learn-sleep-basics-with-phoebe/materials/official-course-map.md`
3. The stylesheet `:root` block (first 30 lines) for the palette tokens:
   `/Users/phoebe/learn-sleep-basics-with-phoebe/assets/style.css`

## Page skeleton (keep every component)

toolbar (crumb EXACTLY `<a href="../index.html">learn-sleep-basics-with-phoebe</a> / Session N of 6`,
#toggle-all, #zoom-toggle) · masthead (eyebrow "Learn Sleep Basics with Phoebe · Session N of 6",
h1 with one `<span class="accent">`, .sub, .chip-row with the level chip given in your outline, an
audience chip, a materials chip, the time chip "45 min", .agenda a1-a4 with flex weights 1/4/5/1) ·
main.wrap · section#intro (Part 0 "Where we start": kicker, .lede that reintroduces Noor as
constructed, the `.callout.tip` "Not medical advice." box (short, one or two sentences, with a GP
pointer and a link to Stress Control session 6), .legend pills copied from the template,
.callout.win "★ What you walk out with tonight.") · 3 Parts, each `section.section#part-N` with
section-kicker (klabel "Part N · covers ...", h2, `.tag.concept "N min live"`), a `.lede`, ONE
figure, two `details.card` accordions (summary: `.mode.live` or `.mode.self`, title, `.mini`,
`.caret ▶`), and a `.callout.example` with `span.ex-pill` "Real world" in each Part ·
section#demo-1 Build-along (klabel "Build-along", kicker `.tag.demo "★ 22 min · everyone builds"`,
.lede, ONE figure, `.steps > .step` (5 steps), each with a `.prompt-box.good` carrying a
`span.label` "★ Step N · ...", then one `.callout.tip`) · section#exercise Homework (ol, 4 items,
`.tag.exercise`) · section#quiz (3 x `.quiz-q data-answer="0-based"`, `p.qtext`, four
`button.qopt` "A · ..." to "D · ...", `p.qwhy`; one `p.quiz-score` after the last; vary which
letter is correct) · section#official, h2 EXACTLY "What this session teaches, and where it came
from", `.covered > .covered-row` (pill solid ✓ for each source citation in the map's appendix form,
light ◐ for constructed or linked items), then the `.mono` line EXACTLY "Every fact on this page,
and its verification tier, is recorded in the course's source map." · section.cheat#cheatsheet (h3
"Session N cheat sheet <span>· pin this</span>", .grid-2 of six .cheat-item) · `.callout.next` with
`.nx-pill` "Next session" · footer.pagefoot · `<script src="../assets/app.js?v=1"></script>`.

Head: the template's social meta block with this page's own title, descriptions and URL
(`https://phoebefu6.github.io/learn-sleep-basics-with-phoebe/courses/<file>`);
`<title>Session N · <Title> - learn sleep basics with phoebe</title>`;
`<link rel="stylesheet" href="../assets/style.css?v=1">`. Nothing else external.

First `details.card` in Part 1 is `open`; no other. Sentence case headings. Warm practitioner
voice, concrete, never dry. Inside prompt-boxes escape `&` `<` `>`. 450 to 650 lines is guidance
about depth, never a target.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash, anywhere (prose, code, aria-labels, comments). Hyphen only.
- No meta text: never "this course", "in this course", "the course teaches", "banned here",
  "built with". State the professional norm directly with its reason. "session 5" cross-references
  are fine.
- Attribution "by Phoebe Fu" in the footer.
- Every number comes from the map or is labelled constructed / modelled / assumed. Bench numbers
  are ONLY those in the map's canon table and rung lines (half-life 5 h unless stated).
- Contested evidence: teach the disagreement; never resolve what the literature has not (screens).
- Never "lottery" or "lotteries".
- No Chinese terms.
- Do not reteach the seams: the two-process model (sleep pressure and body clock), schedules,
  lie-ins, all-nighters (Stress Control s4); mental switching off / shutdown routine (Stress
  Control s5); insomnia treatment, CBT-I detail, when to see a GP in depth (Stress Control s6).
  One sentence and a link is the most any page gives them.
- Not medical advice: never diagnose, never quote a clinical cut-off, never recommend
  supplements, melatonin or medication. Say "a GP or doctor" for anything lasting.
- Names must not collide with siblings: do not title anything "The sleep bench", "Recovery is
  part of the work", "Your stress plan"; do not use the case names Malia, Priyanka, Tomas, Rosa.
  The only person is Noor (constructed). Do not invent colleagues with names.
- Figure ids and classes use your page prefix (below), never `s1a`..`s1d` or `s4a`..`s4c`.

## Figure grammar (hand-drawn, every figure)

Palette, ONLY these hexes: `#65548C` accent · `#453A63` deep · `#574878` mid · `#D2CBE4` soft ·
`#F5F2FA` tint · `#211C2E` ink · `#5E5770` muted · `#D4CEE0` faint · `#ECE8F3` hairline ·
`#94560F` amber (the contrast colour) · `#6E3F0A` amber ink · `#FBF2E6` amber tint · `#FFFFFF` ·
universal reds `#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" xmlns="http://www.w3.org/2000/svg"
  role="img" aria-label="the data, not the shape">` > `<defs>` + `<style>` + content, then
  `<figcaption>🔍 Click to zoom - takeaway</figcaption>`. Grow H, never W.
- Prefix per figure: `s<session><letter>` (session 2: s2a, s2b, s2c, s2d), used for every class and id.
- Copy the template's `<defs>` (wobble filter `PSk`, optional hachure `PHc`, optional arrow marker
  `PAr`) and its text classes (`.PH` 800 12px ink heading · `.PL` 600 12px ink · `.PS` 400 11px
  muted · `.PB` 800 11px amber ink · `.PA` 700 11px accent · `.PV` 800 16-18px deep value · `.PW`
  800 12px white on a dark fill · `.PN` 400 12px muted note). ALL shapes sit inside ONE
  `<g filter="url(#PSk)" fill="none" stroke="#211C2E" stroke-width="2" ...>`; ALL `<text>` sit
  OUTSIDE that group. Never below 10.5px.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, (box width - 20) / 6.4 at 11px. Full-width note
  under 110 chars, 22px below the last row, H clears it by 8px. Text inside a box must sit fully
  inside it (a checker flags text crossing a box edge and text overlapping text). When in doubt,
  shorten.
- Draw the MECHANISM (thresholds on a lux ladder, the three windows of a day, the two halves of a
  night, a nap's inertia dip, a diary week as bars), never decoration, never a mascot.

## Voice and honesty

Noor is constructed and every page says so once in Part 0. Light levels of her rooms are assumed
illustrations (the map's bench section lists them). Each Part gets a "Real world" callout that is a
common, recognisable situation, not a fabricated news story or named person.

## Cross-links (absolute URLs)

- Stress Control s4: https://phoebefu6.github.io/learn-stress-control-with-phoebe/courses/04-the-sleep-bench.html
- Stress Control s5: https://phoebefu6.github.io/learn-stress-control-with-phoebe/courses/05-recovery-is-part-of-the-work.html
- Stress Control s6: https://phoebefu6.github.io/learn-stress-control-with-phoebe/courses/06-your-stress-plan.html
- Office Energy: https://phoebefu6.github.io/learn-office-energy-with-phoebe/
- Meditation: https://phoebefu6.github.io/learn-meditation-with-phoebe/
- Hub: https://phoebefu6.github.io/learn-with-phoebe/
External links get " ↗" inside the link text.

## Footer chain and session titles

Footer left: `Session N of 6 · learn-sleep-basics-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>`
Footer right: `<a href="PREV">← Prev: Title</a> &nbsp;·&nbsp; <a href="NEXT">Next: Title →</a>`;
session 6: `<a href="05-...">← Prev: ...</a> &nbsp;·&nbsp; <a href="../index.html">Course home →</a>`.

Session titles and files (exact, sentence case, one accent span in h1):
1. What a night is made of - `01-what-a-night-is-made-of.html`
2. Light by day - `02-light-by-day.html`
3. Light by night - `03-light-by-night.html`
4. The caffeine and light bench - `04-the-caffeine-and-light-bench.html`
5. The room, the glass and the nap - `05-the-room-the-glass-and-the-nap.html`
6. A week you can keep - `06-a-week-you-can-keep.html`
