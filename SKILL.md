---
name: eyad-presentation
description: Eyad's presentation system, v2 of the "Ultimate Presentation Prompt". Builds visually stunning, animated slide decks as one self-contained HTML file (flat SVG art, GSAP, circle transitions, speaker notes, timer) plus the speaker scripts (English full script and one unified Egyptian Arabic PDF). Use whenever Eyad asks to make, redesign, restyle, "perfect" or animate a presentation or deck (university talks such as SBE270 standards topics, SBES150, SBEN325 project discussions, team presentations), or asks for a presentation script, per-member scripts or an Egyptian Arabic script. Also use when he mentions the Ultimate Presentation Prompt, the showcase deck, or "same style as the previous presentation".
---

# Eyad's presentation skill (v2)

v1 was `references/v1-ultimate-presentation-prompt.md`: a PowerPoint deck with Morph transitions. v1's planning steps still apply (understand the material, one topic motif, a short palette, a story arc, speaker notes).

v2 is what Eyad has approved across four decks. Its default output is **one HTML file**: a 1920×1080 stage with fonts and GSAP inlined, so it works offline from a USB stick.

It also delivers:
- the speaker notes, built from an English full script;
- when asked, **one unified Egyptian Arabic script PDF**.

Use v1's .pptx path only if he names PowerPoint.

**Reference decks.** Open them when you need the bar, and read their builders for patterns (`references/past-decks.md`):

| Deck | Path |
|---|---|
| Home Healthcare | `~/Data/Personal/Studying/Uni/Standards/presentations/presentation4/` (mascot, house art) |
| Boycott Phase 1 | `~/Data/Personal/Studying/Uni/Modeling/Project/Boycott_phase1/presentation/` (best animations, data charts) |
| Data Warehousing | `~/Downloads/Data Warehousing deck/` (packet motif, SQL panels, restyle of an existing deck) |
| Visual style showcase | `~/Data/Personal/Studying/Uni/Operation Research/Project/presentation/showcase/The_95_Promise_Showcase.html` |

## 0. First decide which job this is

| Job | What you may change |
|---|---|
| **New deck** from a statement PDF or materials | Everything: slide plan, dividers, a separate thank-you slide |
| **Restyle / "perfect" an existing deck** | **Style and motion only.** |

When restyling, keep the slide count, the slide order, the speaker per slide and the text (you may fix typos and swap em dashes for commas or colons).

The presenters have already rehearsed against the numbering. Lesson learned: adding section dividers and splitting off a thank-you slide had to be undone ("presenters already adapted to the slides number and content"). If a structural change would clearly help, **propose it, don't do it**.

## 1. Read the material
- Read the course statement PDF and find:
  - the topic text and the required points;
  - the **rubric**: when "Definitions 25%" is listed, give the key terms their own definitions slide;
  - the talk length (10 min including Q&A ≈ 14–17 slides; 15 min ≈ 20–21);
  - the speakers and their order.
- Use facts from the materials. Anything added from your own knowledge gets `[verify]` in the English script only, never on a slide.
- Write the core message in one sentence. The arc is hook → context → key ideas → evidence → takeaway.

## 2. Design direction (one per topic, never a template look)
- **Motif that carries meaning** and moves across slides. Examples:
  - a home-device mascot that hops between slides (home healthcare);
  - a network of people catching a boycott;
  - five coloured hospital systems sending packets into one warehouse.
  
  The motif should *explain* something. In the warehouse deck, mixed shapes go into ETL and uniform blue blocks come out.
- **Palette:** background, ink, muted, one accent, one dark (for dividers and code), plus up to five category colours if the topic has categories. Respect a theme someone already requested (the DW deck had to stay "Cobalt").
- **Type** (default, embedded as base64):
  - **Fraunces** for display, with one *italic accent word* per title in the accent colour;
  - **Figtree** for body text;
  - **DM Mono** for kickers, labels, numbers and code.
  
  Sizes: titles about 76 px, body 23–32 px, nothing under 16 px.
- **Art:** flat SVG drawn in code (`art.py`). No stock photos, no clip-art, no emoji.
- **Stage texture:** one subtle texture behind everything (dot grid, newsprint columns or warm light).
- Details: `references/design-and-motion.md`.

## 3. Slide plan before code
Write a table with one row per slide: speaker, time, layout, the one idea, and its **scene** (what moves and why).

Layouts that worked:
- title with art;
- agenda as a track;
- dark divider with a giant number and an agenda that marks finished parts;
- definition cards;
- before/after table;
- comparison;
- process pipeline with flowing packets;
- code panel with an output table;
- big number / bar drop;
- concentric rings;
- roadmap;
- final statement with three cards;
- thank-you;
- references (backup).

## 4. Build: copy `template/`
- Copy `~/.claude/skills/eyad-presentation/template/` into the project folder. It holds `build_deck.py`, `art.py`, `deck.css`, `deck.js`, `fonts/` and `vendor/`.
- Edit the slides in `build_deck.py`. Each `add(slide(...), note)` pairs a slide with its spoken note.
- Run `python3 build_deck.py`. It writes the HTML and `<Title> - Full Script.md`.
- **Engine (deck.js):**
  - `fit()` scales the stage to any screen.
  - Transition: a circle in the next slide's accent colour grows from the old slide's `data-ox/oy`, then a hole opens from the new slide's focal point.
  - Generic entrances come from `data-fx="up|fade|pop|kids|kidsl"` plus `data-at`. Titles split by word with SplitText (`.big` titles split by line).
  - Code panels type in line by line. Packets (`art.pk`) loop along `art.lane` paths.
  - Per-slide `SCENE[name]` comes from `data-scene`. A `gsap.context` per slide is reverted on leave, so loops never leak.
  - Keys: arrows, click and right-click move; **N** notes, **T** timer (red after the talk length), **F** fullscreen, **R** replay, `#n` deep link.
- Footer: current speaker · deck name · `n / N`, plus a progress bar.
- Python is 3.9 on this Mac: no backslashes inside f-string `{}` expressions, so build such strings outside first.

## 5. Motion rules (what Eyad approved and corrected)
- Every slide has a scene that tells *its* idea. Examples:
  - a strike-through, then the clean value pops in;
  - a bar drops from 10.0% to 7.3% while the number counts;
  - the SQL types in, then "Run", then the output rows count up;
  - packets that fail a check fall off the path.
- Idle loops stay small, slow and anchored: a gentle yoyo sine, 1–3 s.
  - Nothing orbits or floats around. The rejected version had a cat's tail swinging around the wrong pivot.
  - One-off effects (dust appearing) play once, they don't loop.
  - Ants march one way and fade; they don't bounce back and forth.
- Rotate parts around **their own box** (`transformOrigin: '0% 100%'`). Never use a hard-coded `svgOrigin` inside art that gets placed or scaled elsewhere.
- **Layering is drawn back to front.** Roof over walls, cloud over raindrops, table over ants. Check every overlap in a screenshot.
- GSAP `x/y/rotation` replace an SVG element's existing `transform` attribute. Wrap anything you animate in its own inner `<g>`. Use `fromTo` for movement, so state never accumulates on replay.
- On dark slides, the mascot and other line art switch to light ink (`.ondark`).

## 6. QA loop (always, before saying done)
```
node ~/.claude/skills/eyad-presentation/tools/shot.js "/abs/deck.html" OUTDIR 1,2,3,... 4500   # final frame of each slide
python3 ~/.claude/skills/eyad-presentation/tools/sheet.py OUTDIR                               # 2x3 contact sheets, Read them
node ~/.claude/skills/eyad-presentation/tools/walk.js "/abs/deck.html" [MIDDIR]                # real transitions, fwd+back, JS errors
```
Look for: overlaps, text cut by masks, empty half-slides, collapsed grids, wrong layering, numbers that don't match the text, things outside the 120 px margins, and the footer colliding with content (keep content above y≈990). Fix, rebuild, and re-shoot only the slides you touched. Bugs already hit are listed in `references/design-and-motion.md` § Known bugs.

## 7. Scripts
- **English full script** (`<Title> - Full Script.md`): the builder generates it from the notes. Each slide gets `## Slide N`, a `SPEAKER: name (time)` line, and spoken text with `[cues]` and `[verify]`. The deck's N panel shows the same text.
- **Egyptian Arabic script:** **one unified file for the whole team**, not one per member. Write it, then render it with `tools/md_to_pdf.py`. The format is in `references/scripts.md`:
  - Egyptian slang with English technical terms.
  - Plain spoken text: no cues, no on-screen notes, no Q&A prep, no verify notes.
  - Emphasis only with **bold** and `==colour==` highlights.
  - One coloured banner per speaker and a small "Slide N · Title" label.
  - Each part ends with a natural hand-over line ("اتفضل يا أحمد").

## 8. Deliver
Reply briefly with:
- the absolute path of the HTML (and the PDF);
- what changed or what the deck does;
- the keys;
- anything left `[verify]`;
- what you did *not* do but could (such as the Arabic script).

Don't overwrite the user's original file; write the new deck next to it. Don't use em dashes in slide copy. Keep it plain and human: no emoji, no slogans.

## 9. Keep this skill alive
After each deck, add new lessons here or in the references: corrections Eyad made, and bugs and their fixes. Add the deck to `references/past-decks.md`.
