"""Flat SVG art helpers (worked example: the Data Warehousing deck).

Reusable: svg(), cyl(), lane() + pk() (packets that deck.js loops along a path), ico() line icons, code() SQL panel.
Topic-specific examples kept for reference: warehouse() (a building drawn strictly back-to-front), hero().
Replace the palette and the motif for every new topic.
Rules: draw back-to-front (later = on top); anything GSAP will move gets its OWN <g> (GSAP x/y/rotation
overwrite an existing transform attribute); give hand-drawn shapes classes, not ids, unless a lane needs an id.
"""

INK, MUTED, RULE = "#121A2B", "#5B6678", "#DCE2EC"
COB, COBD, COBL, WASH, NAVY = "#2350D8", "#1A3AA6", "#7E9BF0", "#E6ECFB", "#0F1729"
EHR, LAB, IMG, PHR, BIL = "#2350D8", "#16A38A", "#8A5CF0", "#E8A317", "#E5573F"
SRC = [("EHR", "patient records", EHR), ("Labs", "test results", LAB), ("Imaging", "X-ray, MRI, CT", IMG),
       ("Pharmacy", "prescriptions", PHR), ("Billing", "invoices", BIL)]
SRCC = [c for _, _, c in SRC]


def svg(w, h, body, cls="", style=""):
    return f'<svg class="art {cls}" viewBox="0 0 {w} {h}" style="{style}">{body}</svg>'


def cyl(x, y, w, h, col, label="", sub="", cls="cyl", fs=22):
    """A database cylinder, top-left at (x, y)."""
    rx, ry = w / 2, w * .17
    cx = x + rx
    t = (f'<g class="{cls}">'
         f'<path d="M{x} {y + ry} v{h} a{rx} {ry} 0 0 0 {w} 0 v{-h}Z" fill="{col}"/>'
         f'<path d="M{x} {y + ry + h * .36} a{rx} {ry} 0 0 0 {w} 0 M{x} {y + ry + h * .7} a{rx} {ry} 0 0 0 {w} 0" '
         f'fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3"/>'
         f'<ellipse cx="{cx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="{col}"/>'
         f'<ellipse cx="{cx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="#fff" fill-opacity=".38"/>')
    if label:
        t += f'<text x="{cx}" y="{y + ry + h * .58}" text-anchor="middle" class="cyl-l" font-size="{fs}">{label}</text>'
    if sub:
        t += f'<text x="{cx}" y="{y + h + ry * 2 + 30}" text-anchor="middle" class="cyl-s">{sub}</text>'
    return t + "</g>"


def warehouse(x, y, w, cls="wh", cols=6, rows=3, label=""):
    """The warehouse: a gabled building with an open bay full of data crates. (x, y) = top-left of the walls."""
    h, rh = w * .62, w * .30
    bx, by, bw, bh = x + w * .1, y + h * .16, w * .8, h * .72
    t = f'<g class="{cls}">'
    t += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{NAVY}" stroke-width="5"/>'
    t += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#18233D"/>'
    cw, chh = bw / cols, bh / rows
    for r in range(rows):
        sy = by + (r + 1) * chh
        t += f'<line x1="{bx + 6}" x2="{bx + bw - 6}" y1="{sy - 3}" y2="{sy - 3}" stroke="#33405E" stroke-width="5"/>'
        for c in range(cols):
            col = [COB, "#4D74E8", COBL][(r + c) % 3]
            t += (f'<rect class="crate" x="{bx + c * cw + cw * .14}" y="{sy - 6 - chh * .62}" width="{cw * .72}" '
                  f'height="{chh * .62}" rx="4" fill="{col}"/>')
    # roof on top of the wall line, then the round gable window
    t += f'<path d="M{x - w * .06} {y + 2} L{x + w / 2} {y - rh} L{x + w * 1.06} {y + 2}Z" fill="{NAVY}"/>'
    gx, gy = x + w / 2, y - rh * .42
    t += (f'<circle cx="{gx}" cy="{gy}" r="{rh * .26}" fill="#fff"/>'
          f'<g transform="translate({gx} {gy}) scale({rh * .011})">'
          f'<ellipse cx="0" cy="-9" rx="11" ry="4" fill="{COB}"/><path d="M-11 -9v16a11 4 0 0 0 22 0v-16" fill="none" stroke="{COB}" stroke-width="3.4"/>'
          f'<path d="M-11 -1a11 4 0 0 0 22 0" fill="none" stroke="{COB}" stroke-width="3.4"/></g>')
    if label:
        t += f'<text x="{x + w / 2}" y="{y + h + 42}" text-anchor="middle" class="cap-s">{label}</text>'
    return t + "</g>"


def lane(id_, d, cls="lane"):
    return f'<path id="{id_}" class="{cls}" d="{d}"/>'


def pk(lane_id, col, n=3, dur=2.4, at=1.2, size=18, shape="sq"):
    """n packets that loop along lane_id. data-k staggers them."""
    s = size / 2
    out = ""
    for k in range(n):
        if shape == "dot":
            g = f'<circle r="{s}" fill="{col}"/>'
        else:
            g = f'<rect x="{-s}" y="{-s}" width="{size}" height="{size}" rx="{size * .24}" fill="{col}"/>'
        out += f'<g class="pk" data-lane="{lane_id}" data-k="{k}" data-n="{n}" data-d="{dur}" data-at="{at}" opacity="0">{g}</g>'
    return out


def ico(name, s=48, col=COB, sw=3.4):
    """Small line icons on a 48 box."""
    P = {
        "clock": '<circle cx="24" cy="24" r="17"/><path class="hand" d="M24 24V13"/><path d="M24 24l7 5"/>',
        "file": '<path d="M13 6h15l9 9v27H13z"/><path d="M28 6v9h9M18 25h12M18 32h12"/>',
        "chart": '<path d="M8 40h34"/><path d="M13 34V24M21 34V16M29 34V22M37 34V10"/>',
        "cloud": '<path d="M14 36h21a8 8 0 0 0 0-16 11 11 0 0 0-21 2 7 7 0 0 0 0 14z"/>',
        "pulse": '<path d="M5 26h9l4-10 7 20 5-14 3 4h10"/>',
        "brain": '<circle cx="12" cy="14" r="4"/><circle cx="36" cy="12" r="4"/><circle cx="24" cy="26" r="4"/><circle cx="12" cy="38" r="4"/><circle cx="37" cy="36" r="4"/><path d="M15 16l6 7M33 14l-6 9M21 29l-6 6M27 28l7 6"/>',
        "lock": '<rect x="11" y="21" width="26" height="20" rx="4"/><path d="M16 21v-6a8 8 0 0 1 16 0v6"/><path d="M24 29v5"/>',
        "key": '<circle cx="15" cy="24" r="7"/><path d="M22 24h20M36 24v7M42 24v5"/>',
        "eye": '<path d="M4 24s7-12 20-12 20 12 20 12-7 12-20 12S4 24 4 24z"/><circle cx="24" cy="24" r="5"/>',
        "user": '<circle cx="24" cy="16" r="7"/><path d="M10 41c1-9 7-13 14-13s13 4 14 13"/>',
        "users": '<circle cx="17" cy="17" r="6"/><circle cx="33" cy="17" r="6"/><path d="M5 40c1-7 6-11 12-11s11 4 12 11M27 30c1-1 4-1 6-1 6 0 11 4 12 11"/>',
        "bed": '<path d="M6 36V14M6 28h36v8M42 36v-8"/><rect x="18" y="20" width="22" height="8" rx="3"/><circle cx="12" cy="23" r="4"/>',
        "return": '<path d="M38 18H14l7-7M14 18l7 7"/><path d="M10 30h24a6 6 0 0 1 0 12h-6"/>',
        "flask": '<path d="M19 6h10M21 6v13L10 39a3 3 0 0 0 3 4h22a3 3 0 0 0 3-4L27 19V6"/><path d="M15 31h18"/>',
        "steth": '<path d="M12 6v12a9 9 0 0 0 18 0V6"/><path d="M21 27v5a8 8 0 0 0 16 0v-4"/><circle cx="37" cy="24" r="4"/>',
        "shield": '<path d="M24 5l16 6v12c0 10-7 17-16 20C15 40 8 33 8 23V11z"/><path d="M17 24l5 5 9-10"/>',
        "check": '<path d="M10 25l9 9 19-20"/>',
        "x": '<path d="M13 13l22 22M35 13L13 35"/>',
        "coin": '<ellipse cx="24" cy="14" rx="14" ry="6"/><path d="M10 14v20c0 3 6 6 14 6s14-3 14-6V14M10 24c0 3 6 6 14 6s14-3 14-6"/>',
        "plug": '<path d="M6 24h10M32 24h10"/><path d="M16 14h8a10 10 0 0 1 0 20h-8z"/><path d="M24 14v-0M30 18h-4M30 30h-4"/>',
        "bolt": '<path d="M27 4L11 27h12l-3 17 17-24H25z"/>',
        "search": '<circle cx="21" cy="21" r="12"/><path d="M30 30l11 11"/>',
        "gear": '<circle cx="24" cy="24" r="6"/><path d="M24 6v6M24 36v6M6 24h6M36 24h6M11 11l4 4M33 33l4 4M37 11l-4 4M15 33l-4 4"/>',
        "upload": '<path d="M24 32V8M15 17l9-9 9 9"/><path d="M8 30v10h32V30"/>',
        "sliders": '<path d="M8 14h32M8 24h32M8 34h32"/><circle cx="16" cy="14" r="4" fill="#fff"/><circle cx="31" cy="24" r="4" fill="#fff"/><circle cx="20" cy="34" r="4" fill="#fff"/>',
        "db": '<ellipse cx="24" cy="11" rx="14" ry="5"/><path d="M10 11v26c0 3 6 5 14 5s14-2 14-5V11M10 24c0 3 6 5 14 5s14-2 14-5"/>',
        "scales": '<path d="M24 6v34M14 40h20M8 12h32"/><path d="M8 12l-5 12h10zM40 12l-5 12h10z"/>',
    }
    return (f'<svg class="ico" width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="{col}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{P[name]}</svg>')


def hero(uid="h"):
    """Five silos send packets into one warehouse (title and thank-you slides)."""
    t = ""
    ys = [40, 190, 340, 490, 640]
    for i, ((name, _, col), y) in enumerate(zip(SRC, ys)):
        yc = y + 55
        t += lane(f"{uid}l{i}", f"M190 {yc} C 330 {yc}, 330 560, 476 560")
    for i, ((name, _, col), y) in enumerate(zip(SRC, ys)):
        t += f'<g class="silo">{cyl(60, y, 130, 82, col, name, fs=21)}</g>'
    t += warehouse(470, 420, 340, cols=6, rows=3)
    for i, (_, _, col) in enumerate(SRC):
        t += pk(f"{uid}l{i}", col, n=2, dur=2.6, at=1.6 + i * .25)
    t += f'<text x="640" y="690" text-anchor="middle" class="cap-s">one warehouse</text>'
    t += f'<text x="125" y="800" text-anchor="middle" class="cap-s">five systems</text>'
    return svg(840, 820, t, "hero")


def code(fname, sql, dialect="PostgreSQL"):
    import re
    KW = r"\b(INSERT|INTO|SELECT|FROM|JOIN|ON|WHERE|AND|GROUP|BY|ORDER|DESC|AS|CREATE|TABLE|SERIAL|PRIMARY|KEY|INT|REFERENCES|NUMERIC)\b"
    FN = r"\b(COUNT|ROUND|AVG)\b"

    def hl(line):
        out, i = "", 0
        tok = re.compile(r"('[^']*')|(--.*$)|" + KW + "|" + FN + r"|(\b\d+(?:\.\d+)?\b)|(::\w+)", re.M)
        for m in tok.finditer(line):
            out += esc(line[i:m.start()])
            s = esc(m.group(0))
            if m.group(1): out += f'<i class="st">{s}</i>'
            elif m.group(2): out += f'<i class="cm">{s}</i>'
            elif m.group(3): out += f'<i class="kw">{s}</i>'
            elif m.group(4): out += f'<i class="fn">{s}</i>'
            elif m.group(5): out += f'<i class="nu">{s}</i>'
            else: out += f'<i class="ty">{s}</i>'
            i = m.end()
        return out + esc(line[i:])
    lines = "".join(f'<div class="ln"><span class="no">{k}</span>{hl(l) or "&nbsp;"}</div>' for k, l in enumerate(sql.strip("\n").split("\n"), 1))
    return (f'<div class="code"><div class="ch"><span class="dots"><i></i><i></i><i></i></span><b>{fname}</b>'
            f'<span>{dialect}</span></div><div class="cb">{lines}</div></div>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def motif(uid="m"):
    """Generic title motif: five coloured sources stream packets into one hub. Swap for the topic's own motif."""
    t = ""
    for i, c in enumerate(SRCC):
        y = 80 + i * 130
        t += lane(f"{uid}l{i}", f"M90 {y} C 300 {y}, 300 350, 520 350")
    for i, c in enumerate(SRCC):
        y = 80 + i * 130
        t += f'<g class="src"><circle cx="60" cy="{y}" r="30" fill="{c}"/></g>'
        t += pk(f"{uid}l{i}", c, n=2, dur=2.4, at=1.2 + i * .2)
    t += f'<g class="hub"><circle cx="600" cy="350" r="92" fill="{NAVY}"/><circle cx="600" cy="350" r="56" fill="{COB}"/></g>'
    return svg(740, 700, t, "motif")
