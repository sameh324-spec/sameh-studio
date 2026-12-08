# -*- coding: utf-8 -*-
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

LAT = "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
INK = "#0B0B0F"; PAPER = "#F4F4F7"; OR1, OR2 = "#FF8A5C", "#FF5A2B"
TILE = "#101015"; LINE = "#26262F"

_f = TTFont(LAT); _gs = _f.getGlyphSet(); _cm = _f.getBestCmap(); _up = _f["head"].unitsPerEm

def glyph(ch):
    gn = _cm[ord(ch)]; pen = SVGPathPen(_gs); _gs[gn].draw(pen)
    bp = BoundsPen(_gs); _gs[gn].draw(bp)
    return pen.getCommands(), _gs[gn].width, bp.bounds

def word(text, tracking=0):
    out, x = [], 0
    for ch in text:
        d, w, _ = glyph(ch)
        if d: out.append(f'<path transform="translate({x} 0)" d="{d}"/>')
        x += w + tracking
    return "".join(out), x - tracking

def s_group(box, ratio, fill, cy_shift=0.0, cx_shift=0.0):
    d, w, bb = glyph("S"); xmin, ymin, xmax, ymax = bb
    gh, gw = ymax - ymin, xmax - xmin
    s = (box * ratio) / gh
    cx = box/2 - (xmin + gw/2)*s + cx_shift*box
    cy = box/2 + (ymin + gh/2)*s + cy_shift*box
    return f'<g transform="translate({cx:.2f} {cy:.2f}) scale({s:.5f} {-s:.5f})" fill="{fill}"><path d="{d}"/></g>'

G = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0.85" y2="1">'
     f'<stop offset="0" stop-color="{OR1}"/><stop offset="1" stop-color="{OR2}"/></linearGradient></defs>')

def mark_tile():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<rect width="512" height="512" rx="132" fill="url(#g)"/>{s_group(512,0.44,INK)}</svg>'''

def mark_tag():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<path d="M64 190 L190 64 H376 A72 72 0 0 1 448 136 V376 A72 72 0 0 1 376 448 H136 A72 72 0 0 1 64 376 Z" fill="url(#g)"/>
<circle cx="140" cy="140" r="17" fill="{INK}"/>
{s_group(512,0.38,INK,cy_shift=0.045,cx_shift=0.045)}</svg>'''

def mark_ring():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<rect width="512" height="512" rx="132" fill="{TILE}"/>
<rect x="18" y="18" width="476" height="476" rx="116" fill="none" stroke="url(#g)" stroke-width="20"/>
{s_group(512,0.40,"url(#g)")}</svg>'''

def lockup(mark_body, mark_h=250, word_size=300, gap=0.30):
    """mark_body: inner svg content of a 512 box (no <svg> wrapper)"""
    wd, ww = word("Souqly", -10)
    s = word_size/_up
    cap = 0.72*word_size
    total_w = mark_h + gap*mark_h + ww*s
    total_h = max(mark_h, cap)
    y_base = (total_h - cap)/2 + cap
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {total_h:.0f}">{G}
<g transform="scale({mark_h/512:.5f})">{mark_body}</g>
<g transform="translate({mark_h + gap*mark_h:.1f} {y_base:.1f}) scale({s:.6f} {-s:.6f})" fill="{PAPER}">{wd}</g></svg>'''

def body(svg):
    return svg.split(">",1)[1].rsplit("</svg>",1)[0]

marks = {"tile": mark_tile(), "tag": mark_tag(), "ring": mark_ring()}
for k,v in marks.items():
    open(f"mark-{k}.svg","w").write(v)
    open(f"lockup-{k}.svg","w").write(lockup(body(v)))
print("written")
