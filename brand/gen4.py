# -*- coding: utf-8 -*-
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

LAT = "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
ARF = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
INK = "#0B0B0F"; PAPER = "#F4F4F7"; OR1, OR2 = "#FF8A5C", "#FF5A2B"; MUT="#9C9CA8"

def load(path):
    f = TTFont(path); return f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm

L_gs, L_cm, L_up = load(LAT)
A_gs, A_cm, A_up = load(ARF)

def gpath(gs, cm, ch):
    gn = cm[ord(ch)]
    pen = SVGPathPen(gs); gs[gn].draw(pen)
    bp = BoundsPen(gs); gs[gn].draw(bp)
    return pen.getCommands(), gs[gn].width, bp.bounds

def fit(ch, gs, cm, up, box=512, ratio=0.62, fill=None, dy=0.0):
    d, w, bb = gpath(gs, cm, ch)
    xmin, ymin, xmax, ymax = bb
    gw, gh = xmax-xmin, ymax-ymin
    s = (box*ratio)/max(gw, gh)
    cx = box/2 - (xmin+gw/2)*s
    cy = box/2 + (ymin+gh/2)*s + dy*box
    return f'<g transform="translate({cx:.2f} {cy:.2f}) scale({s:.6f} {-s:.6f})"><path d="{d}" fill="{fill}"/></g>', (gw*s, gh*s)

G = (f'<defs><linearGradient id="g" x1="0" y1="1" x2="0.9" y2="0">'
     f'<stop offset="0" stop-color="{OR2}"/><stop offset="1" stop-color="{OR1}"/></linearGradient>'
     f'<linearGradient id="gl" x1="0" y1="1" x2="0.2" y2="0">'
     f'<stop offset="0" stop-color="{OR2}"/><stop offset="1" stop-color="{OR1}"/></linearGradient></defs>')

# ── 1) حرف السين ──
seen, seen_box = fit("س", A_gs, A_cm, A_up, ratio=0.70, fill="url(#g)")
mk1 = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}{seen}</svg>'
print("seen box", [round(v) for v in seen_box])

# ── 2) خط صاعد + سهم ──
mk2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<path d="M92 402 C 168 396 196 300 262 268 C 316 242 350 214 392 146"
 fill="none" stroke="url(#gl)" stroke-width="62" stroke-linecap="round"/>
<path d="M330 122 L410 118 L404 198" fill="none" stroke="url(#gl)" stroke-width="62" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

# ── 3) كرتونة + سهم ──
mk3 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<rect x="96" y="252" width="320" height="176" rx="26" fill="url(#g)"/>
<path d="M96 300 H416" stroke="{INK}" stroke-width="16" opacity=".55"/>
<path d="M256 300 V428" stroke="{INK}" stroke-width="16" opacity=".35"/>
<path d="M256 250 V120" fill="none" stroke="{PAPER}" stroke-width="52" stroke-linecap="round"/>
<path d="M186 176 L256 100 L326 176" fill="none" stroke="{PAPER}" stroke-width="52" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

# ── 4) وردمارك ──
def word_parts(text, tracking):
    out, x = [], 0
    for ch in text:
        d, w, bb = gpath(L_gs, L_cm, ch)
        out.append((ch, d, x, bb))
        x += w + tracking
    return out, x - tracking

def wordmark(size, tracking=-22, split=4, c1=PAPER, c2="url(#gl)"):
    parts, total = word_parts("Souqly", tracking)
    s = size / L_up
    body = ""
    for ch, d, x, bb in parts:
        fill = c1 if ("Souqly".index(ch) < split) else c2
        body += f'<path transform="translate({x} 0)" d="{d}" fill="{fill}"/>'
    return body, total*s, s

body, ww, s = wordmark(300)
mk4_word = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ww:.0f} 400">{G}<g transform="translate(0 320) scale({s:.6f} {-s:.6f})">{body}</g></svg>'
# فاڤيكون: حرف q لوحده
q, qbox = fit("q", L_gs, L_cm, L_up, ratio=0.72, fill="url(#g)")
mk4_icon = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}{q}</svg>'
print("q box", [round(v) for v in qbox])

for name, svg in (("mk1",mk1),("mk2",mk2),("mk3",mk3),("mk4",mk4_word),("mk4icon",mk4_icon)):
    open(f"{name}.svg","w").write(svg)
print("ok")
