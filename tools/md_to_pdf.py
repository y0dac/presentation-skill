"""Turn a speaker-script .md (Arabic/English, RTL) into a styled PDF using headless Brave/Chrome.

usage: python3 tools/md_to_pdf.py "Eyad - Script (Egyptian Arabic).md"
Handles the subset the scripts use: #/##/### headings, paragraphs, - and 1. lists, > quotes, ---, **bold**,
and [stage cues] (styled as muted chips).
"""
import html
import re
import subprocess
import sys
from pathlib import Path

BROWSER = "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
FONTS = Path.home() / "Library" / "Fonts"

CSS = f"""
@font-face {{ font-family: Alexandria; src: url('file://{FONTS}/Alexandria-Variable.ttf'); font-weight: 100 900; }}
@font-face {{ font-family: 'DM Mono'; src: url('file://{FONTS}/DMMono-Regular.ttf'); }}
@font-face {{ font-family: Gloock; src: url('file://{FONTS}/Gloock-Regular.ttf'); }}
@page {{ size: A4; margin: 14mm 16mm 14mm; }}
html {{ background: #FFFFFF; }}
body {{ font-family: Alexandria, sans-serif; font-weight: 350; color: #141A22; font-size: 12pt; line-height: 1.75;
        background: #FFFFFF; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
h1 {{ font-weight: 700; font-size: 22pt; line-height: 1.3; margin: 0 0 6pt; }}
h1 + p {{ color: #5C6370; margin-top: 0; }}
h2 {{ font-weight: 650; font-size: 15pt; margin: 18pt 0 6pt; padding-top: 10pt; border-top: 2px solid #E2492F;
      break-after: avoid; }}
h3 {{ font-weight: 650; font-size: 13pt; color: #BF3720; margin: 14pt 0 4pt; break-after: avoid; }}
p {{ margin: 6pt 0; }}
strong {{ font-weight: 650; }}
ul, ol {{ margin: 4pt 0; padding-inline-start: 18pt; }}
li {{ margin: 2pt 0; }}
blockquote {{ margin: 6pt 0 10pt; padding: 6pt 12pt; background: #F6F4EE; border: 1px solid #DDD7CA;
              border-inline-start: 4px solid #1E5E66; border-radius: 6px; font-size: 11pt; color: #3a414c; }}
blockquote p {{ margin: 0; }}
hr {{ border: 0; height: 0; margin: 6pt 0; }}
.cue {{ display: inline-block; font-size: 10pt; font-weight: 450; color: #5C6370; background: #E7E3D7;
        border-radius: 4px; padding: 0 6pt; margin: 0 2pt; line-height: 1.6; }}
h2, h3 {{ unicode-bidi: plaintext; }}
section.slide {{ break-inside: avoid; }}
.hi {{ color: #B24423; font-weight: 600; }}
h1 {{ font-family: Alexandria, sans-serif; color: #22303C; border-bottom: 3px solid #D4572F; padding-bottom: 6pt; margin-bottom: 4pt; }}
h2 {{ font-size: 18pt; color: #fff; background: #22303C; border: 0; border-radius: 8px; padding: 6pt 14pt; margin-top: 22pt; }}
h2:nth-of-type(1) {{ background: #D4572F; }} h2:nth-of-type(2) {{ background: #2C6E5D; }}
h2:nth-of-type(3) {{ background: #345C9C; }} h2:nth-of-type(4) {{ background: #B07A10; }}
h3 {{ font-family: 'DM Mono', monospace; font-weight: 500; font-size: 11pt; color: #66707D; direction: ltr; text-align: right;
      margin: 16pt 0 2pt; letter-spacing: .3pt; }}
body {{ font-size: 13pt; line-height: 1.85; }}
"""


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]", r'<span class="cue">\1</span>', t)
    t = re.sub(r"==(.+?)==", r'<span class="hi">\1</span>', t)
    return t


def convert(md):
    out, para, lst = [], [], None

    def flush():
        nonlocal para, lst
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para = []
        if lst:
            out.append(f"</{lst}>")
            lst = None

    for line in md.splitlines():
        s = line.strip()
        if not s:
            flush()
            continue
        m = re.match(r"(#{1,3}) (.*)", s)
        if m:
            flush()
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            continue
        if s == "---":
            flush()
            out.append("<hr>")
            continue
        if s.startswith(">"):
            flush()
            out.append(f"<blockquote><p>{inline(s.lstrip('> '))}</p></blockquote>")
            continue
        m = re.match(r"(-|\d+\.) (.*)", s)
        if m:
            if para:
                out.append(f"<p>{inline(' '.join(para))}</p>")
                para = []
            kind = "ul" if m.group(1) == "-" else "ol"
            if lst != kind:
                if lst:
                    out.append(f"</{lst}>")
                out.append(f"<{kind}>")
                lst = kind
            out.append(f"<li>{inline(m.group(2))}</li>")
            continue
        para.append(s)
    flush()
    return "\n".join(out)


def main(src):
    src = Path(src).resolve()
    body = convert(src.read_text())
    doc = (f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
           f"<style>{CSS}</style></head><body>{body}</body></html>")
    tmp = src.with_suffix(".tmp.html")
    tmp.write_text(doc)
    pdf = src.with_suffix(".pdf")
    subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", f"file://{tmp}"], check=True, capture_output=True)
    tmp.unlink()
    print("wrote", pdf)


if __name__ == "__main__":
    main(sys.argv[1])
