# -*- coding: utf-8 -*-
import gen3 as g

PAPER = "#F4F4F7"
mark_body = g.body(g.mark_tile())
up = g._up
wd, ww = g.word("Souqly", -10)

# 1) standalone mark svg (favicon source)
open("souqly-mark.svg","w").write(g.mark_tile())
open("../icons/favicon.svg","w").write(g.mark_tile())

# 2) header lockup svg (inline string too)
mark_h, word_size = 250, 300
s = word_size/up
cap = 0.72*word_size
total_w = mark_h + 0.30*mark_h + ww*s
total_h = max(mark_h, cap)
y_base = (total_h-cap)/2 + cap
def lockup_svg(extra_attrs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {total_h:.0f}" {extra_attrs}>'
            f'<g transform="scale({mark_h/512:.6f})">{mark_body}</g>'
            f'<g transform="translate({mark_h+0.30*mark_h:.1f} {y_base:.1f}) scale({s:.6f} {-s:.6f})" fill="{PAPER}">{wd}</g></svg>')
open("souqly-logo.svg","w").write(lockup_svg())
open("/tmp/lockup_inline.txt","w").write(lockup_svg('class="logo" role="img" aria-label="Souqly" height="26"'))

# 3) maskable variant: full-bleed tile, S inside safe zone
maskable = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{g.G}
<rect width="512" height="512" fill="url(#g)"/>{g.s_group(512,0.34,g.INK)}</svg>'''
open("../icons/maskable.svg","w").write(maskable)
print("viewBox", round(total_w), round(total_h))
