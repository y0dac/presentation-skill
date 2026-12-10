# presentation-skill

A Claude Code skill I use to build university presentations. It is the second version of my "Ultimate Presentation Prompt" (kept in `references/`).

Each deck comes out as one HTML file: a 1920×1080 stage with the fonts and GSAP inlined, so it runs offline from a USB stick. It has flat SVG art, circle transitions between slides, speaker notes, a timer and a footer with the current speaker. The skill also writes the speaker scripts, in English and in Egyptian Arabic.

## What is inside

- `SKILL.md`: the workflow. Read the material, pick a design direction, plan the slides, build, check, write the scripts.
- `references/`: palettes and components, motion rules, known bugs and their fixes, script formats, notes on past decks, and the v1 prompt.
- `template/`: a working starter deck (`build_deck.py`, `deck.css`, `deck.js`, `art.py`) with fonts and GSAP.
- `tools/`: Playwright screenshots (`shot.js`), a keyboard walk through the deck (`walk.js`), contact sheets (`sheet.py`) and a Markdown to PDF script for the Arabic scripts (`md_to_pdf.py`).

## Use

Copy the folder to `~/.claude/skills/eyad-presentation/`, then ask Claude Code for a deck or type `/eyad-presentation`.

To try the template on its own:

```
cp -R template my-deck && cd my-deck
python3 build_deck.py
```

The screenshot tools need `playwright-core`. Set `PW` to its path if it is not installed where Node can find it.

## Credits

Fonts: Fraunces, Figtree and DM Mono, all under the SIL Open Font License. Animation: GSAP with DrawSVG, SplitText and MorphSVG, under the GSAP standard license.
