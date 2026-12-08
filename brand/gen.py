# -*- coding: utf-8 -*-
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

LAT = "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
AR  = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
INK = "#0B0B0F"
OR1, OR2 = "#FF8A5C", "#FF5A2B"
DARKTILE = "#101015"
LINE = "#22222A"

_font = TTFont(LAT)
_gs = _font.getGlyphSet()
_cmap = _font.getBestCmap()
_upem = _font["head"].unitsPerEm

def glyph(ch, tracking=0):
    gn = _cmap[ord(ch)]
    pen = SVGPathPen(_gs)
    _gs[gn].draw(pen)
    bp = BoundsPen(_gs)
    _gs[gn].draw(bp)
    return pen.getCommands(), _gs[gn].width, bp.bounds

def word_path(text, tracking=0):
    parts, x = [], 0
    for ch in text:
        d, w, _ = glyph(ch)
        if d:
            parts.append(f'<path transform="translate({x} 0)" d="{d}"/>')
        x += w + tracking
    return "".join(parts), x - tracking

def word_svg(text, size, fill, tracking=0, y=0):
    d, w = word_path(text, tracking)
    s = size / _upem
    return (f'<g transform="translate(0 {y}) scale({s} {-s})" fill="{fill}">{d}</g>', w * s)

def s_glyph_group(tile=512, height_ratio=0.46, fill=INK, dy=0.0):
    d, w, bb = glyph("S")
    xmin, ymin, xmax, ymax = bb
    gh, gw = ymax - ymin, xmax - xmin
    s = (tile * height_ratio) / gh
    cx = tile / 2 - (xmin + gw / 2) * s
    cy = tile / 2 + (ymin + gh / 2) * s + dy
    return f'<g transform="translate({cx:.2f} {cy:.2f}) scale({s:.5f} {-s:.5f})" fill="{fill}"><path d="{d}"/></g>'

GRAD = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0.9" y2="1">'
        f'<stop offset="0" stop-color="{OR1}"/><stop offset="1" stop-color="{OR2}"/></linearGradient></defs>')

def mark1(size=512):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="{size}" height="{size}">
{GRAD}
<rect width="512" height="512" rx="132" fill="url(#g)"/>
{s_glyph_group(512, 0.44, INK)}
</svg>'''

def mark2(size=512):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="{size}" height="{size}">
{GRAD}
<rect width="512" height="512" rx="132" fill="{DARKTILE}"/>
<rect x="6" y="6" width="500" height="500" rx="127" fill="none" stroke="{LINE}" stroke-width="4"/>
<path d="M170 372 L170 254 A86 86 0 0 1 342 254 L342 372" fill="none" stroke="url(#g)" stroke-width="46" stroke-linecap="round"/>
<rect x="126" y="386" width="260" height="40" rx="20" fill="url(#g)"/>
</svg>'''

def mark3(size=512):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="{size}" height="{size}">
{GRAD}
<rect width="512" height="512" rx="132" fill="{DARKTILE}"/>
<rect x="6" y="6" width="500" height="500" rx="127" fill="none" stroke="{LINE}" stroke-width="4"/>
<path d="M200 236 v-24 a56 56 0 0 1 112 0 v24" fill="none" stroke="url(#g)" stroke-width="36" stroke-linecap="round"/>
<path d="M132 236 h248 a22 22 0 0 1 22 22 v130 a34 34 0 0 1 -34 34 h-224 a34 34 0 0 1 -34 -34 v-130 a22 22 0 0 1 22 -22 z" fill="url(#g)"/>
<circle cx="256" cy="330" r="20" fill="{INK}"/>
</svg>'''

def lockup(mark_fn, out_w=None, dark=True, tagline=False):
    """mark + wordmark side by side, returns svg string"""
    mh = 512
    wd, ww = word_svg("Souqly", 512, "#F4F4F7", tracking=-14)
    # wordmark cap height ~ 0.7*512; scale so cap height = 300
    word_h = 512
    gap = 96
    total_w = mh + gap + ww
    total_h = 560
    tag = ""
    th = 0
    if tagline:
        th = 130
        total_h += th
    body = f'''<g transform="translate(0 24)">{mark_fn(512)}</g>
<g transform="translate({mh + gap} {(total_h - word_h) / 2 - (0 if not tagline else 0)})">{wd}</g>'''
    return total_w, total_h, body

marks = {"m1": mark1, "m2": mark2, "m3": mark3}
for name, fn in marks.items():
    open(f"{name}.svg", "w").write(fn())
print("svgs written")

# wordmark alone for header use (white)
wd, ww = word_svg("Souqly", 512, "#F4F4F7", tracking=-14)
print("word width units", round(ww,1))
