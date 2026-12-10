# Design and motion reference

## Palettes that shipped

| Deck | Palette |
|---|---|
| Home healthcare (warm) | BG #F6EFE4 · ink #22303C · terracotta #D4572F (accent) · sage #3F8F7A · blue #4A78C2 · sun #F2B33D |
| Boycott (newsprint) | BG #F4F1EA · ink #151A1E · red #CE1126 · green #007A3D · amber #D99A2B · slate #3E6A96 · dark dividers #151A1E |
| Data warehousing (cobalt) | BG #F3F5F9 · ink #121A2B · muted #5B6678 · cobalt #2350D8 / #1A3AA6 / #7E9BF0 · wash #E6ECFB · navy #0F1729. Category colours: #2350D8 · #16A38A · #8A5CF0 · #E8A317 · #E5573F |

Rule: the accent is for one word per title, key numbers and active states. Category colours mean something (one per source, speaker or state) and keep that meaning on every slide.

## Type scale (1920×1080 stage)

| Role | Font and size |
|---|---|
| Title | Fraunces 560, 76 px, -1.4 px tracking, one italic accent word (`<em>`) |
| Big title | 124 px |
| Final statement | 72 px |
| Spoken one-liner under a slide (`.say`) | Fraunces, 40–44 px, centred |
| Definition sentence (`.def`) | Fraunces, 42 px, with bold accent terms |
| Body | Figtree, 23–27 px |
| Card titles | Fraunces, 36–46 px |
| Kickers, section labels, step numbers, captions, footer | DM Mono, uppercase with 2–2.5 px tracking |

## Components
- **Card:** white background, 22–26 px radius, a 5 px bottom shadow and a 2 px inset edge. An optional coloured top border (`border-top: 8px solid var(--c)`) carries a category.
- **Masthead:** a 2 px rule with a short accent bar at the left end, and the section label at the right (`02 · The warehouse`).
- **Divider:** dark background, a 380 px light Fraunces number, the part name with an italic word, a one-line description, and "Presented by X" with the speaker's colour. On the right, the agenda: done parts green, the current part accent-coloured. Slowly drifting faint category squares.
- **Code panel** (`art.code`): navy background, a header with traffic-light dots, the file name and the dialect. Mono 19–21 px with line numbers. Colours: keywords blue, functions teal, strings amber, numbers coral.
- **Before/after table:** the "before" text is red-ish with an animated strike (`::after` scaled by `--s`). A packet slides along the arrow, then the "after" chip pops in. Bad rows have a red chip.
- **Mascot** (home deck): one character with moods (smile / open / worried), drawn with ink classes so it can invert on dark slides. A `MASCOT[n] = [x, footY, scale, mood, facing, visible]` table moves it between slides, and the transition circle opens from its centre. Hide it on dense slides.

## Motion vocabulary (GSAP 3 + DrawSVG + SplitText, all inlined)

| Purpose | How |
|---|---|
| Title entrance | SplitText words (or lines for big titles) `yPercent: 115 → 0`, expo.out, with a mask |
| Content | `y: 40, opacity: 0`, power3.out, 0.12–0.2 s stagger |
| Lines and diagrams | `drawSVG: '0%'`, 0.5–1.6 s |
| Bars and charts | `scaleY: 0`, `transformOrigin: 50% 100%` |
| Numbers | count-up from `data-from` to `data-to` |
| Flows | packets looping along `<path class="lane">` with `getPointAtLength`; fade in over the first 8% and out over the last 8%; stagger with `data-k / data-n` |
| Emphasis | `back.out(2–3)` pops only for small objects (icons, dots, chips), never for text blocks |
| Idle | yoyo sine, 1–3 s, small amplitude |
| Transition | accent circle out from the old focal point (0.5 s power2.in), swap, then a radial-mask hole from the new focal point (0.6 s power2.out) |

## Known bugs and their fixes
1. **GSAP `x/y` on an SVG element that already has `transform="translate(...)"` wipes the translate.** The element jumps off-screen (the ants) or sits above the cloud (the rain). Fix: put the position on an outer `<g>` and animate an inner `<g>`; use `fromTo`.
2. **A hard-coded `svgOrigin` breaks once the art is nested or scaled** (the cat's tail orbiting). Fix: use `transformOrigin` relative to the element's own box.
3. **Layering:** a shape drawn later covers an earlier one. The house frame hid the roof, and the chimney showed through the attic. Fix: order the parts chimney → frame → attic → contents → roof stroke.
4. **`display:flex` on a code line drops the whitespace-only text between keyword spans** (`INSERTINTO`). Fix: `.ln{display:block}`.
5. **CSS grid with SVG children:** `1fr` columns expand to the SVG's size. Fix: `repeat(n, minmax(0, 1fr))`.
6. **Class name collisions:** the 4th card got class `c4`, the same as the grid container, and turned into a 1680 px grid. Fix: give children distinct prefixes.
7. **Mascot ink invisible on dark divider slides.** Fix: `inks`/`inkf` classes and `#mascot.ondark` overrides.
8. **Worried face read as angry.** Fix: brows slope down toward the outside (`M77 101 l16 -6 M125 101 l-16 -6`).
9. **Labels overlapping their own bars or numbers.** Fix: place them from the bar geometry (centre x = bar x + width/2, y = bar top − 80).
10. **`.say` lines wrapping into the footer.** Fix: shorten the line, set an explicit font-size, or move it up. Keep everything above y≈990.
11. **An old deck loading Google Fonts from the CDN** fails offline. Fix: always base64-embed the fonts.
