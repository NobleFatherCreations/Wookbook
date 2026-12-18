# BOOKS — per-book content summary + reference-site adaptation plan

**This is the file to point another AI at for "what's built into each
book."** It's the one place that summarizes actual confirmed content,
theme, and design stance per book — not just URLs (that's `sites.json`) or
raw chapter data (that's `chapters.json`). Read `MEMORY.md` first for
overall project status, then this file for book-specific work.

Confidence is labeled per book: **confirmed** = verified against the book's
own live/source HTML directly in this session. **from review doc** =
taken from the user-supplied `source/REVIEW-SUMMARY.md`, not independently
re-verified against content. **inferred** = guessed from tagline/title
only — do not treat as fact, check before acting.

---

## The 3 references, and what they actually mean per pass

- **Stripe Press** → typography weight + "this is a real object" feel: a
  title/cover page, dramatic type scale, considered physical presentation.
- **Aeon** → long-form reading comfort: optimal measure (~60–70 char),
  line-height, and (where appropriate) a position/progress indicator.
- **Wait But Why** → wayfinding across many chapters: a real contents page,
  "chapter N of M," a resources hub.

None of these are default-on. Each book gets checked against its own
stance before any of the three gets applied — see Loop below for why that
matters.

---

## loop — The Loop **[confirmed, deeply]**

*"The machine that learns you."* 47 chapters, 8 movements. Content: algorithmic
manipulation, engagement-mechanic design, ad auctions, dark patterns.

**Design status:** look rejected by the owner (18 Dec 2026); redesign pending (Books repo, skill `redesign`). What is live: Self-hosted Fraunces + Public Sans,
20 proper `@font-face` rules, own scroll fade-ins (`.fx-reveal`), own
sticky nav bar, own THE HOUSE tab (was the source of the original leak,
fix ready in `fixes/loop.html`).

**Explicit stance (its own text):** *"this book has no streaks, no
progress bar, no completion percentage, no badge... no stored reading
position."* This is the book's argument, not an oversight.

**Reference adaptation:**
- Stripe Press (cover/type) — ✅ fine to consider, doesn't touch the
  engagement-mechanic taboo. Type scale already strong.
- Aeon (reading comfort minus progress bar) — ✅ measure/line-height fine.
  ❌ **do not add a progress bar, chapter-position counter, or completion
  indicator of any kind.**
- Wait But Why (contents page) — ✅ fine, a table of contents is
  navigation, not a progress mechanic — but keep it a plain list, not a
  gamified "X of 47 read" tracker.

## scale — The Weighing **[confirmed: chapter data, design status, and stance]**

*"How to be right about people."* 38 chapters, 6 movements — calibration,
judgment, evidence-weighing. Real chapter data extracted, same MOVEMENTS/CH
format as Loop (same author, same hand-built engine).

**Design status:** fonts self-hosted (fixed this session). Stance
**confirmed** by a dedicated content-review pass (2026-08-02, see
`.audit-view/scale-content-review.md`): the book states its own house
rules verbatim — *"House rules: no streaks, no progress %, no nags, no
tracking"* (code comment) plus matching hero/footer badges ("No account ·
No tracking · Nothing stored · Works offline · Free forever"). Same
no-gamification stance as Loop, confirmed rather than inferred. It does
show a plain "N of 38" position locator in the chapter crumb — that's a
location marker, not a progress bar, and should stay that way.

That same review also found: Loop cites Scale ~8 times by name and by
direct anchor link (chs. 16, 17, 33, 35 especially — ch. 44 even frames
itself as "The Weighing, applied to this book's own material"), but Scale
never once names or links back to Loop anywhere in its 38 chapters, despite
naming other siblings (Fractal, the Codex) inline elsewhere. Chapter 19's
closing line is an unlinked tease that clearly means Loop ("that is a
different book, and it is coming") — the natural place for a reciprocal
link. Also: Scale's Appendix A field card only draws from 13 of 38
chapters — Movements II and V are completely absent, and chapter 34 (which
the text itself calls "the only mechanism that keeps improving after you
finish the book") is missing from the one artifact meant to be kept.

**Reference adaptation:** stance is now confirmed clean — all 3 references
apply without conflict (calibration/judgment content doesn't call for an anti-progress
stance the way Loop's does, but confirm, don't assume).

## faith — The Sacred Divide **[confirmed]**

**Name: always "The Sacred Divide"** (user instruction, 2026-09-27) — never "The Coercive Control Codex" / "Coercive Control Index". Current source of truth for this book is the Books repo (`NobleFatherCreations/Books`): see its `BOOKS.md` and `docs/SACRED-DIVIDE-AUDIT-2026-09-27.md`.

25–27 traditions × tactics matrix, evidence-graded. **Confirmed in the
book's own text:** *"It will not measure you. No analytics, no tracking,
no storage, no external requests."* Same self-contained ethos as Loop, even
more explicit. A related but distinct edition (`source/projects/faith-index.html`,
5/8 passes done) adds: *"no engagement mechanics"* full stop, and
deliberately carries **no shared site chrome at all** (hand-to-person,
offline, sometimes read by people monitored at home).

**Design status (live page):** still has the leaked HOUSE-tab comment
(fix ready, unshipped). A full redesign exists (`source/projects/noble-father-divide.html`,
"The Sacred Divide") — parchment + dark theme, three-register tactic
entries — not deployed, your call pending ("let me look first").

**Reference adaptation:**
- Stripe Press — ⚠️ a cover/title moment is fine in spirit, but keep it
  restrained — this book's whole design language (per Sacred Divide's own
  notes) is about *evidentiary* weight, not luxury-object feel. Gilt rules
  and stamps, not glow effects.
- Aeon — ✅ reading comfort/measure, yes. ❌ no progress bar (same logic as
  Loop, arguably stronger — this book is explicitly anti-tracking).
- Wait But Why — ✅ but the "resources hub" idea fits especially well here
  given the gambling/crisis-support callout pattern already established —
  a calm, findable resources section matters more than usual.

## children — Playground Protectors **[from review doc]**

Kids' book on manipulation/tricky people, written for two audiences at
once (kids + accompanying adults, with an "adult fog" mechanic that hides
adult-register passages from children specifically). Per the review doc:
already has power-up bursts, confetti tied to its own "lighting a mission"
mechanic, per-world weather, comic-panel staggered entrances.

**This is the opposite case from Loop: gamification is *correct* here.**
It's a children's book — motion, reward, and delight are appropriate to
the audience, not a manipulation pattern to avoid.

**Reference adaptation:**
- Stripe Press — ❌ mostly doesn't fit; "premium object" restraint reads
  as cold for a kids' book. Skip.
- Aeon — ❌ optimal adult-prose measure doesn't apply; this isn't long-form
  reading for adults.
- Wait But Why — ✅ partially — the "worlds/missions" structure could use
  a clear map, but keep it playful, not the calm-editorial WBW style.
- **This book mostly doesn't want any of the 3 references as-is.** Treat
  it as its own design language; the review doc's existing work already
  fits it better than importing outside patterns would.

## wook — The Festie Codex **[confirmed: source resolved and content measured, 2026-08-25]**

Festival & field harm reduction, 250,985 words — the second-largest work in
the catalogue. 26 chapters plus 26 appendices (A–Z).

**The "unresolved discrepancy" that blocked this book was never real.**
`festie-codex-full.html` and `source/projects/noble-father-festival.html` are
**byte-identical** (md5 `e917c570…`), and `sites.json` has recorded that as
RESOLVED since 2026-08-03 — this file just never got the update, so the
blocker stood here for three weeks after it was cleared. The title confusion
was with a **third** file, `source/projects/noble-father-festiebible.html`,
which is a different project entirely (The Festie Bible, slug `festival` —
its own section below).

Both copies are deliberate and both must stay: wook is the one project
deployed from this git repo, and Netlify builds the repo-root file, while
`source/projects/` holds the copy every sweep and audit script walks. They
drifted once already (2026-08-05). They are now declared in `sites.json` →
`syncPairs` and `design/audit-registry.py` fails if they differ.

**Content confirmed by reading it** (`content/prose/wook.md`): "zine-style
hard-shadow buttons" per the review doc, plus three structural devices the
review doc never mentioned, all of which matter more than the styling:

- **Counter-Drops** — black ⚡ cards, described by the book itself as "the
  actual moves, word for word, ready to run." ~191 references.
- **Sunrise Sets** — once per chapter the slang drops to zero and the page
  goes warm: "the no-bullsh*t version of everything you just read." A
  pre-written plain-language recap layer, one per chapter, ~38 references.
- **The Kandi Strand** — 26 beads, one lighting per chapter finished, and
  the book calls it a collectible outright. **This book deliberately DOES
  gamify**, unlike Loop/scale/faith. Do not apply their anti-progress stance
  here; it is the opposite case, like Playground Protectors.

**Reference adaptation:**
- Stripe Press — ⚠️ wrong fit, confirmed. The zine aesthetic is intentionally
  raw/DIY. Don't smooth it.
- Aeon — ✅ for the Sunrise Sets and long scenario prose; the measure applies,
  the restraint does not.
- Wait But Why — ✅ strongly. 26 chapters + 26 appendices with "Fast Lanes"
  already described in its own tutorial; it wants a real index.

## festival — The Festie Bible **[confirmed: structured data read, 2026-08-25]**

*"Twelve field guides for the whole festival world."* v6 — the most-revised
project in the catalogue, and until now **the least visible: no BOOKS.md
section, no chapters.json record, and no `content/prose/` extraction.** It
was findable only by knowing the filename.

Not a chapter book. Twelve **role-based editions**, each built on an acronym,
in `content/festie-bible-data.json` (452 KB, built by
`design/extract-festie-bible.py` from a 183-page PDF via OCR):

`grove` (G.R.O.V.E., Women Attendees) · `bass` · `rave` · `pride` ·
`create` · `sound` · `market` · `hold` · `care` · `lead` · `event` · `safe`

Each guide carries `intro`, `checks`, `outline`, `sentences` and
`scenarios` (17 in the Women Attendees edition alone). The role targeting is
the distinguishing feature of this book and of nothing else in the catalogue
— it is the same field knowledge cut by *who you are at the festival*, not
by topic.

**Two caveats before working on it:**
- `design/extract-festie-bible.py` is **not currently re-runnable** — it
  hardcodes an absolute OCR path in a scratchpad that no longer exists, plus
  `/home/user/Wookbook/` with a capital W. The JSON output is fine; the
  regeneration path is broken.
- Its outbound links were once only TikTok, email and crisis lines (fixed
  2026-08-12 by adding House + hub links).

**Reference adaptation:**
- Stripe Press — ⚠️ same zine caution as wook.
- Aeon — ✅ for scenario prose.
- Wait But Why — ✅ the twelve editions are a natural index; a "which guide
  is mine?" chooser is the obvious front door and does not exist.

## fractal — The Fractal **[from review doc]**

"The architecture, 29 sectors wide." Per review doc: already has "cover
entrances and pull-quote marks" — i.e., a Stripe-Press-like cover moment is
already partially built.

**Reference adaptation:** Stripe Press — ✅ already partially applied,
extend rather than redo. Aeon/WBW — unconfirmed, no chapter data extracted
yet (checked directly: no MOVEMENTS/CH pattern found).

## fracture — The Fracture (was "All Fracture", then "The Fracture Everywhere"; shortened to "The Fracture" 2026-08-12) **[from review doc]**

"The wealth transfer · 195 citations." Title in review doc: "All Fracture
— The Reading Edition" (old title). Per review doc: has a "Fraunces drop cap"
already — a Stripe-Press-style typographic flourish already exists.

**Reference adaptation:** Stripe Press — ✅ partially done (drop cap).
Aeon — likely a strong fit given "Reading Edition" framing suggests it's
meant for sustained reading already. Wait But Why — the "sibling of Loop"
relationship (per Loop's own chapter 19 blurb) suggests cross-linking
between the two would help both books' navigation. **No chapter data
extracted yet — different authoring format than Loop/Scale, confirmed by
direct check.**

## feminine — The Sovereign Divine Feminine **[from review doc]**

42 chapters, recovery for women. Per review doc: "brass chapter rules"
already exist — another partial Stripe Press treatment in place.

**Reference adaptation:** Stripe Press — ✅ partially done, extend. Aeon —
likely fits (42 chapters implies sustained long-form reading). Wait But
Why — a real contents page would help at 42 chapters; no chapter data
extracted yet.

## shadowroot — The Root **[from review doc, deeply described]**

18-step guided shadow-work practice, not a conventional chapter book —
described in the review doc as having a "plumb line" depth visualization,
breathing exercise synced to a 12-second count, body-map interaction.

**This is a guided tool/practice, not a reading book.** Forcing Wait But
Why's "contents page" framing onto an 18-step sequential practice would
work against its design (you're meant to move through it in order, once,
not browse it like a table of contents).

**Reference adaptation:** Stripe Press — maybe for an opening/closing
moment only. Aeon — the reading-comfort typography still applies to its
prose passages. Wait But Why — ❌ skip; a step sequence isn't a chapter
index.

## playbook — The Pattern Decoder **[confirmed: data extracted and validated, 2026-08-25]**

**LIVE since 2026-10-27: v15 "Wayfinding"** (deploy `6ae07f8d1d3cc016c185f5cc`, site noblepatterns, https://noblefathercreations.com/playbook). A metro-signage world: ten lettered, coloured lines; 310 stations; "change here for" interchanges; 109 routes; answer-first entries with four short steps; private by default (one scrambled `ui-state` entry only when saving is on); a green Leave button on every page; rest-a-line; station codes (G 01) with search by code; printable one-page station card; keys 1-4. Overpass for signs, Atkinson Hyperlegible Next for reading. Vivid line colours (solid tiles on Home, ten-colour stripe, glows) with a Quiet colours setting; ten phone upgrades (back to top, step bar, Paste, Text size, opt-in buzz, swipe tip, read-aloud with on-device voices only, touch-feel CSS). Every entry re-read for plain wording (mean reading grade 8.7 to 7.8). Built by `design/build-decoder-v15.py` (Books repo) behind a byte-for-byte gate; source of the page is `instruments/playbook/index.html` in Books and `content/prose/_raw/playbook-v15.html` in Wookbook (identical to live). Design record `instruments/playbook/DESIGN.md`; plan `docs/DECODER-V15-ARCHITECTURE.html`; tests `scripts/decoder-verify.js` (109 checks); accuracy flags `docs/DECODER-CONTENT-FLAGS.md`. The v15 sources (builder, app, tests) live in the Books repo.

**Previous (v14, live 2026-10-24 to 2026-10-27, replaced by v15):** 310 entries (349 source tactics, 39 merged as aliases), each in five parts (In short, Understand it, Is this it?, What you can do, Go deeper) built from 24 written fields. Built by `design/build-decoder-v10.py`; deployed file is `content/prose/_raw/playbook-v10.html` in Wookbook and `instruments/playbook/index.html` in Books (identical). Theme: an observatory at night. 310 stars in 10 constellations on a canvas sky, now set as a "grimoire" editorial: sharp hairline glass, film grain, Astra (the guide's own typeface) thin capitals, Cormorant italic for quotes and labels, Inter body at 1.85. Design stance: for a reader who is hurting and unsure. Plain words, a safety-first entry for the 105 safety-sensitive tactics, no gamification, Calm mode, private reading that stores nothing, and an optional reading pause. Older notes below describe v7 to v10 and are history.

"349 tactics · type what happened." An interactive lookup/reference compendium,
not a linear book — confirmed by reading its own data, no longer inferred.

**Three datasets**, all now in `content/playbook-data.json` (built by
`design/extract-playbook-data.py`, which asserts the counts):

- `CODEX_COMPLETED` — **the source of truth.** 349 tactics × 38 fields, all
  349/349 populated: `what_it_sounds_like`, `boundary_script`, `response_options`,
  `this_may_not_be_it_when`, `common_false_positives`, `discernment_questions`,
  `psychological_mechanism`, `safety_note`, `misuse_warning`, `related_tactics`.
- `COMPENDIUM` — **do not use as a content source.** Same 349 names, but
  patchy: `sounds` on 226/349 (123 non-empty), `why` and `healthy` on 81/349,
  101 entries flagged `stub`. It looks like the simple version and is actually
  the incomplete one.
- `RECIPES` — 109 validated tactic *sequences* (Grooming, Love Addiction
  Engineering…), each naming its component tactics in order. All 109
  cross-reference cleanly. No other project in the catalogue has anything
  like this.

Four tiers: Reference-only 244, Detected 81, Pattern-only 16, Watch-only 8.
"Detected" means the live tool can flag that tactic in pasted text.
24 categories.

**Design status:** no git-tracked authoring source has ever existed; what the
repo holds is a byte-mirror of the live page. Re-verified against live
2026-08-25 — content byte-identical, but **live carries a Cloudflare Web
Analytics beacon the mirror does not.** External request on a book page,
contradicts the self-contained rule; flagged, not removed.

**Known defect:** `Gaslighting` → `what_it_sounds_like` contains
`"You're rememb it all wrong."` — a truncated word, unfixed (content, not code).

**Reference adaptation:**
- Stripe Press — ⚠️ a cover moment is fine, but this is a working reference, not
  a volume to be read; restraint over object-feel.
- Aeon — ❌ mostly doesn't apply. Nobody reads 349 entries start to finish.
- Wait But Why — ✅ strongly. Findable, searchable, cross-linked. The
  `related_tactics` field already contains the link graph; it just isn't drawn.

**Short-form stance — this is the catalogue's best short-form asset.** Each
entry carries its own hook (`what_it_sounds_like`), its own close
(`boundary_script`), and — uniquely — its own disconfirming case
(`this_may_not_be_it_when`). See `design/build-decoder-clips.py` and
`content/decoder-clips.json` for the 349-clip manifest. **The disconfirming
beat is not optional decoration; it is what keeps the entry's own
`misuse_warning` true once the entry leaves the book.**

**Update 2026-10-22 (v10, not yet deployed):** redesigned: search by everyday words, two-question guide, 10 plain groups + 7 settings, entries in five parts with a 30-second summary; build `design/build-decoder-v10.py`. Live is still v7.

**Update 2026-10-20 (v9, not yet deployed):** 310 entries (349 minus 39 merged-away aliases), every entry written for its own tactic with no shared boilerplate, explicit `safety_sensitive` flag (105), a `#/about` safeguards page, alias redirects. See MEMORY.md for the pipeline.

## music — The Listening Room **[confirmed: rebuilt from the audio itself, 2026-08-12]**

"Sorted by what each song is for." Not a book — a media page, and the only
project whose payload is not a single HTML file (176 mp3s alongside it). The
3 book-shaped references mostly don't apply; the press.stripe.com "title/cover
moment" does, and drove the record-sleeve treatment.

**Content (measured, not inferred):** 176 tracks, 14h 50m, recovered from the
user's Drive folder `14TecSqJSZOlYlT7bHPsKqBdHsGdUC0ea` ("MP3 music") plus its
`dad` and `New` subfolders. 183 files seen; 7 pairs turned out to be the same
Suno generation saved under two names (identified by the `id=` in the ID3
comment) and were collapsed to one track each, the discarded name kept in
`alsoKnownAs`. **Durations come from `ffprobe`, never estimated.** Titles are
derived from filenames — 173 of 176 files have no ID3 title, only a
"made with suno" comment carrying a real creation date and generation id.

**Six shelves, by purpose not genre** (the one editorial layer — assigned from
title keywords, since these files carry no genre metadata):
The Reckoning (39) · The Descent (23) · The Frequency (38) ·
The Dragon Cycle (10) · The Festival Floor (52) · The Tender Room (14).
A seventh catch-all shelf, The Wider Catalogue, exists in the data model but is
currently empty and does not render.

**Design stance:** dark, brass single accent, Fraunces + Karla only (timecodes
use `tabular-nums` rather than a third face). Per-track sleeve art is generated
from the shelf's hue, so colour actually encodes which shelf a track is on. This
book WANTS a player and real motion — it is the opposite case to Loop and faith,
which refuse interactive flourish. Autoplay is forbidden here (a past autoplay
hijack was a real bug on the hub).

**Architecture note — the exception to "one self-contained file":** the audio
cannot be inlined, so it is the only external request any project makes. Every
audio URL is therefore ABSOLUTE (`https://noblemusic.netlify.app/audio/…`),
because the page is served both at its own domain and at
`noblefathercreations.com/music` through a proxy rewrite.

**Generated, not hand-maintained:** `python3 scripts/build-music.py` reads
`deploy/music/MANIFEST.json` and writes `deploy/music/index.html` and
`source/projects/noble-father-music.html` as identical bytes. Do not hand-edit
either output.

---

## Priority order for finishing this plan

1. Diff wook's two candidate files (blocking any wook design work).
2. ~~Check scale for its own stance statements~~ — done, confirmed clean
   (2026-08-02).
3. Extract chapter data for fracture/feminine (both already have partial
   Stripe Press treatment per the review doc — worth finishing what's
   started before adding new patterns).
4. Investigate playbook/root/music structure directly rather than relying
   on tagline inference.
