#!/usr/bin/env python3
"""Deck builder template: one self-contained HTML file (fonts + GSAP inlined), flat SVG art, speaker notes.

Copy this whole template/ folder into the project, then replace the example slides.
Keys in the deck: arrows / click / right-click move, N notes, T timer, F fullscreen, R replay, #n in the URL.
Speaker notes are written to SCRIPT_OUT (English full script), which is also the base for the Arabic script.
Run:  python3 build_deck.py
"""
import base64
import html
import json
import re
from pathlib import Path

import art
from art import svg, lane, pk, ico, code, SRCC

HERE = Path(__file__).resolve().parent
TITLE = "Deck title"
OUT = HERE / f"{TITLE}.html"
SCRIPT_OUT = HERE / f"{TITLE} - Full Script.md"
FOOT_MID = "COURSE · TOPIC · TEAM"
MINUTES = 10                                   # timer turns red after this
SPEAKERS = ["Speaker A", "Speaker B"]          # footer shows the current one
ACC, DARK = "#2350D8", "#0F1729"               # keep in step with :root in deck.css

S, NOTES = [], []


def add(body, note):
    """note = what the speaker says (~45-60 s). [square brackets] become stage cues in the notes panel."""
    S.append(body)
    NOTES.append(note)


def slide(body, spk, accent=ACC, cls="", scene="", ox=1800, oy=980, sec="", time=""):
    """ox/oy = where the circle transition opens from: put it on the slide's focal art (or the mascot)."""
    mast = f'<div class="mast"></div><div class="sec">{sec}</div>' if sec else ""
    return (f'<section class="slide {cls}" data-speaker="{spk}" data-time="{time}" data-accent="{accent}" '
            f'data-scene="{scene}" data-ox="{ox}" data-oy="{oy}">{mast}{body}</section>')


AGENDA = ["Part one", "Part two", "Part three"]


def divider(k, name, sub, spk):
    items = "".join(f'<div class="{"on" if i == k else "done" if i < k else ""}"><b>{i:02d}</b>{t}</div>'
                    for i, t in enumerate(AGENDA, 1))
    return slide(f'''
  <div class="num">{k:02d}</div><div class="dname">{name}</div>
  <div class="dsub" data-fx="up" data-at=".5">{sub}</div>
  <div class="dspk" data-fx="up" data-at=".75"><i></i>Presented by {spk}</div>
  <div class="agenda" style="left:1220px;top:390px" data-fx="kidsl" data-at=".4">{items}</div>''',
                 spk, accent=DARK, cls="divider", scene="divider", ox=200, oy=200)


# ================================================================== example slides (replace)
A, B = SPEAKERS
add(slide(f'''
  <div class="kicker" style="left:120px;top:190px" data-fx="up" data-at="0">Course · Topic</div>
  <div class="ttl big" style="top:240px">A title with one <em>italic</em> word</div>
  <div class="lede" style="left:122px;top:620px;width:820px" data-fx="up" data-at=".6">One-line promise of the talk.</div>
  <div class="team" style="left:120px;top:760px" data-fx="up" data-at=".9">{A} · {B}</div>
  <div class="abs" style="left:1060px;top:200px;width:740px" data-fx="fade" data-at=".2">{art.motif("t1")}</div>''',
          A, scene="motif", ox=1430, oy=560),
    "Hook first: say the core message in one sentence. [point at the art] Explain the motif in a few words.")

add(divider(1, "Part <em>one</em>", "What this part covers, in one line.", A),
    "[hand-over if the speaker changes] Short line that opens the part.")

cards = "".join(f'<div class="card" style="height:420px"><div class="n">{i:02d}</div><h3>Term {i}</h3><p>Definition in one plain sentence.</p></div>'
                for i in range(1, 4))
add(slide(f'''
  <div class="ttl">Three <em>definitions</em></div>
  <div class="grid3 abs" style="left:120px;top:260px" data-fx="kids" data-at=".3" data-st=".16">{cards}</div>
  <div class="say" style="top:820px" data-fx="up" data-at="1.4">The takeaway line, <em>with the key words in italic.</em></div>''',
          A, sec="01 · Part one", ox=960, oy=480),
    "Read each definition in your own words, one example each.")

sql = """SELECT dept, COUNT(*) AS n
FROM   visits
GROUP  BY dept;"""
add(slide(f'''
  <div class="ttl">Code that <em>types in</em></div>
  <div class="abs" style="left:120px;top:260px;width:900px" data-fx="up" data-at=".3">{code("query.sql", sql)}</div>''',
          B, sec="01 · Part one", ox=560, oy=420),
    "Walk through the query line by line as it appears.")

add(slide('''
  <div class="final" style="top:300px">The one sentence everyone should <em>remember.</em></div>''',
          B, sec="Takeaway", ox=960, oy=540),
    "Repeat the core message, then thank the audience.")

add(slide(f'''
  <div class="ttl big" style="top:250px">Thank you.<br><em>Questions?</em></div>
  <div class="team" style="left:120px;top:640px" data-fx="up" data-at=".8">{A} · {B}</div>''',
          B, ox=960, oy=540),
    "Thank you. We are happy to take questions.")

NS = len(S)
assert NS == len(NOTES)


# ------------------------------------------------------------------ notes and script
def note_html(i):
    t = re.sub(r"\[(.+?)\]", r'<span class="cue">[\1]</span>', html.escape(NOTES[i - 1]))
    return f"<p>{t}</p>"


spk_of = [re.search(r'data-speaker="([^"]+)"', s).group(1) for s in S]
script = [f"# {TITLE}: full script", "", "Press N in the deck to see these notes on screen.", ""]
for i in range(1, NS + 1):
    script += [f"## Slide {i}", "", f"SPEAKER: {spk_of[i - 1]}", "", NOTES[i - 1], ""]
SCRIPT_OUT.write_text("\n".join(script))


# ------------------------------------------------------------------ assemble
def font_face(fam, file, weight="100 900", style="normal"):
    b = base64.b64encode((HERE / "fonts" / file).read_bytes()).decode()
    return f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{b}) format('truetype');font-weight:{weight};font-style:{style};font-display:block}}"


fonts = "".join([font_face("Fraunces", "Fraunces-VF.ttf"), font_face("Fraunces", "Fraunces-Italic-VF.ttf", style="italic"),
                 font_face("Figtree", "Figtree-VF.ttf", "300 900"), font_face("DM Mono", "DMMono-Regular.ttf", "400"),
                 font_face("DM Mono", "DMMono-Medium.ttf", "500")])
vendor = "\n".join((HERE / "vendor" / f).read_text() for f in ["gsap.min.js", "DrawSVGPlugin.min.js", "SplitText.min.js"])
CSS, JS = (HERE / "deck.css").read_text(), (HERE / "deck.js").read_text()
JS = JS.replace("s > 900", f"s > {MINUTES * 60}")
fs_icon = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">'
           '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>')
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title><style>{fonts}{CSS}</style></head>
<body><div id="stage">
{"".join(S)}
<div id="wipe"></div>
<div id="foot"><span class="spk"></span><span class="mid">{FOOT_MID}</span><span class="num"></span></div>
<div id="prog"><i></i></div>
</div>
<button id="fs" title="Fullscreen (F)">{fs_icon}</button>
<div id="notes"><div class="body"></div></div><div id="timer" class="mono"></div>
<div id="help">→ next · ← back · F fullscreen · N notes · T timer · R replay</div>
<script>{vendor}</script>
<script>window.NOTES={json.dumps({i: note_html(i) for i in range(1, NS + 1)})};</script>
<script>{JS}</script>
</body></html>'''
OUT.write_text(page)
print(f"wrote {OUT.name}: {len(page) / 1e6:.2f} MB, {NS} slides")
