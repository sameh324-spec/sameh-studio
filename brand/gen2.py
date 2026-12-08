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

def word_group(text, size, fill, tracking=0):
    d, w = word(text, tracking); s = size / _up
    return f'<g transform="scale({s} {-s})" fill="{fill}">{d}</g>', w * s

def s_group(tile, ratio, fill, dy=0.0, dx=0.0):
    d, w, bb = glyph("S"); xmin, ymin, xmax, ymax = bb
    gh, gw = ymax - ymin, xmax - xmin
    s = (tile * ratio) / gh
    cx = tile/2 - (xmin + gw/2)*s + dx*tile
    cy = tile/2 + (ymin + gh/2)*s + dy*tile
    return f'<g transform="translate({cx:.2f} {cy:.2f}) scale({s:.5f} {-s:.5f})" fill="{fill}"><path d="{d}"/></g>'

G = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0.85" y2="1">'
     f'<stop offset="0" stop-color="{OR1}"/><stop offset="1" stop-color="{OR2}"/></linearGradient></defs>')

def m1():  # S على مربع برتقالي
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<rect width="512" height="512" rx="132" fill="url(#g)"/>{s_group(512,0.44,INK)}</svg>'''

def m2():  # S برتقالي جوه حلقة على خلفية غامقة
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<rect width="512" height="512" rx="132" fill="{TILE}"/>
<rect x="16" y="16" width="480" height="480" rx="120" fill="none" stroke="url(#g)" stroke-width="22"/>
{s_group(512,0.40,"url(#g)")}</svg>'''

def m3():  # S على «منصة» — الحرف واقف على قاعدة
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<rect width="512" height="512" rx="132" fill="{TILE}"/>
<rect x="6" y="6" width="500" height="500" rx="127" fill="none" stroke="{LINE}" stroke-width="4"/>
{s_group(512,0.34,"url(#g)",dy=-0.06)}
<rect x="168" y="372" width="176" height="34" rx="17" fill="url(#g)"/></svg>'''

def lockup(mark_svg, mark_size=512, word_size=300, gap=0.16, tagline=False):
    wd, ww = word_group("Souqly", word_size, PAPER, tracking=-10)
    # cap height of word ~0.72*word_size
    cap = word_size*0.72
    m = mark_svg.replace("<svg", '<g').replace("</svg>", "</g>")
    # place: mark occupies mark_size box
    mscale = mark_size
    total_w = mark_size*(1+gap) + ww
    h = max(mark_size, cap)
    y_word = (h - cap)/2 + cap
    inner = f'''<g transform="translate(0 0) scale({mscale/512})">{mark_svg.split(">",1)[1].rsplit("</svg>",1)[0]}</g>
<g transform="translate({mark_size*(1+gap)} {y_word})">{wd}</g>'''
    tag = ""
    if tagline:
        tag = f'<text x="{mark_size*(1+gap)}" y="{y_word+58}" font-family="Noto Sans Arabic" font-size="42" fill="#9C9CA8">سوقها — استشارات وتحليل وتسويق للتجار</text>'
        h = h + 76
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {h:.0f}">{G}{inner}{tag}</svg>', total_w, h

for n, fn in (("a1", m1), ("a2", m2), ("a3", m3)):
    open(f"{n}.svg", "w").write(fn())

lk, w, h = lockup(m1())
open("lockup.svg", "w").write(lk)
print("lockup size", round(w), round(h))
