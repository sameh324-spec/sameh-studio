# -*- coding: utf-8 -*-
import subprocess, io
from PIL import Image, ImageDraw, ImageFont
import gen4 as g4
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

INK=g4.INK; PAPER=g4.PAPER; MUT="#9C9CA8"; OR="#FF6B3D"; SURF="#111114"; LINEC="#22222A"; BG="#08080A"
LATB="/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
ARB="/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
ARR="/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"
MONO="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
G = g4.G

# ── 1) س بوزن أسخن ──
f=TTFont("/usr/share/fonts/truetype/noto/NotoSansArabic-Black.ttf")
gs=f.getGlyphSet(); cm=f.getBestCmap(); gn=cm[ord("س")]
pen=SVGPathPen(gs); gs[gn].draw(pen); bp=BoundsPen(gs); gs[gn].draw(bp)
d=pen.getCommands(); xmin,ymin,xmax,ymax=bp.bounds; gw,gh=xmax-xmin,ymax-ymin
s=(512*0.84)/max(gw,gh); cx=512/2-(xmin+gw/2)*s; cy=512/2+(ymin+gh/2)*s
mk1=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{G}
<g transform="translate({cx:.2f} {cy:.2f}) scale({s:.6f} {-s:.6f})"><path d="{d}" fill="url(#g)"/></g></svg>'''

mk2 = g4.mk2 if hasattr(g4,"mk2") else None
mk2 = open("mk2.svg").read()
mk3 = open("mk3.svg").read()
mk4 = open("mk4.svg").read()
mk4icon = open("mk4icon.svg").read()

open("c1.svg","w").write(mk1)

def body(svg): return svg.split(">",1)[1].rsplit("</svg>",1)[0]

def lockup(mark_svg, mark_h=250, word_size=300, gap=0.30, two_tone=False):
    if two_tone:
        wd, ww, s = g4.wordmark(word_size, tracking=-22)
        total_w = ww; total_h = word_size*0.75
        y = total_h*0.78
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {total_h:.0f}">{G}'
                f'<g transform="translate(0 {y:.1f}) scale({s:.6f} {-s:.6f})">{wd}</g></svg>')
    parts, total = g4.word_parts("Souqly", -10)
    wd = "".join(f'<path transform="translate({x} 0)" d="{d}"/>' for ch, d, x, bb in parts)
    ww = total
    s = word_size/g4.L_up
    cap = 0.72*word_size
    total_w = mark_h + gap*mark_h + ww*s
    total_h = max(mark_h, cap)
    y_base = (total_h-cap)/2 + cap
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {total_h:.0f}">{G}'
            f'<g transform="scale({mark_h/512:.6f})">{body(mark_svg)}</g>'
            f'<g transform="translate({mark_h+gap*mark_h:.1f} {y_base:.1f}) scale({s:.6f} {-s:.6f})" fill="{PAPER}">{wd}</g></svg>')

lockups = {
 "c1": lockup(mk1), "c2": lockup(mk2), "c3": lockup(mk3), "c4": lockup(mk4, two_tone=True),
}
for k,v in lockups.items():
    open(f"lk-{k}.svg","w").write(v)
    subprocess.run(["magick","-background","none",f"lk-{k}.svg","-resize","x58",f"lk-{k}.png"],check=True)
for k,v in {"c1":mk1,"c2":mk2,"c3":mk3,"c4":mk4icon}.items():
    open(f"m-{k}.svg","w").write(v)
    subprocess.run(["magick","-background","none",f"m-{k}.svg","-resize","512x512",f"m-{k}.png"],check=True)

def ar(d, xy, s, size, fill, bold=False, anchor=None):
    fnt = ImageFont.truetype(ARB if bold else ARR, size)
    d.text(xy, s, font=fnt, fill=fill, direction="rtl", language="ar", anchor=anchor)

concepts = [
 ("01","Arabic Letter","الحرف س هو العلامة","m-c1.png","lk-c1.png",True,
  "الحرف س هو العلامة، وبيربط الاسم اللاتيني بالبراند العربي على طول. واضح من ٢٤ بكسل وطالع، وتحت كده بيفضل شكل مميز مش حرف.",
  "مفيش تغيير في اللون ولا الخط."),
 ("02","Growth Line","خط صاعد","m-c2.png","lk-c2.png",True,
  "خط بيطلع لفوق زي خط الأرقام في لوحة الإعلانات: شكل بسيط بيفضل مقروء لحد ١٦ بكسل.",
  "مفيش تغيير في اللون ولا الخط."),
 ("03","Box + Arrow","كرتونة وسهم","m-c3.png","lk-c3.png",True,
  "كرتونة بسهم طالع منها: تجارة ونمو في شكل واحد، والسيلويت بسيط فبيتقري صغير.",
  "السهم أبيض فوق البرتقالي عشان يبان من غير لون تاني."),
 ("04","Wordmark Only","الاسم لوحده","m-c4word.png","lk-c4.png",False,
  "مفيش أيقونة: الاسم هو العلامة، والفاڤيكون بياخد حرف الكيو لوحده عشان يفضل مميز.",
  "اللاتيني متظبط: تتبع أضيق، وأول الاسم أبيض وآخره برتقالي."),
]

for num, name, arname, mark, lock, square, note, extra in concepts:
    small = ("m-c4.png" if num=="04" else mark)
    W,H = 900, 700
    img = Image.new("RGB",(W,H),BG); d = ImageDraw.Draw(img)
    d.text((40,30),num,font=ImageFont.truetype(LATB,34),fill=OR)
    d.text((88,44),name,font=ImageFont.truetype(LATB,24),fill=PAPER)
    ar(d,(W-40,44),arname,20,PAPER,bold=True,anchor="ra")

    m = Image.open(mark).convert("RGBA")
    if square:
        big = m.resize((170,170), Image.LANCZOS); img.paste(big,(40,100),big)
    else:
        # وردمارك عريض في نفس المساحة
        w0,h0 = m.size
        nw = 470; nh = int(h0*nw/w0)
        big = m.resize((nw,nh), Image.LANCZOS); img.paste(big,(40,100+(170-nh)//2),big)

    sm = Image.open(small).convert("RGBA")
    x = 40; y = 292
    for sz in (56,32,16):
        t = sm.resize((sz,sz), Image.LANCZOS); img.paste(t,(x,y),t)
        d.text((x, y+sz+6), f"{sz}px", font=ImageFont.truetype(MONO,11), fill=MUT); x += sz + 36

    d.rounded_rectangle([40,378,860,444], 16, fill=SURF, outline=LINEC)
    lk = Image.open(lock).convert("RGBA")
    if lk.size[1] > 34:
        lk = lk.resize((int(lk.size[0]*34/lk.size[1]), 34), Image.LANCZOS)
    img.paste(lk,(58,378+(66-lk.size[1])//2),lk)
    ar(d,(W-60,404),"سوقها: استشارات وتحليل وتسويق للتجار",15,MUT,anchor="ra")

    px = 40
    for hexv, label in [("#FF8A5C","Orange 400"),("#FF5A2B","Orange 600"),("#08080A","Ink 900"),("#F4F4F7","Paper 50")]:
        d.rounded_rectangle([px,474,px+74,524], 12, fill=hexv, outline=LINEC)
        d.text((px,532),label,font=ImageFont.truetype(MONO,11),fill=MUT)
        d.text((px,546),hexv,font=ImageFont.truetype(MONO,11),fill=MUT)
        px += 96

    d.text((40,568),"URW Gothic Demi", font=ImageFont.truetype(MONO,12), fill=PAPER)
    d.text((40,584),"+ Noto Sans Arabic", font=ImageFont.truetype(MONO,12), fill=PAPER)
    ar(d,(W-60,566),"خط لاتيني هندسي، وخط عربي واحد للنصوص.",14,MUT,anchor="ra")
    ar(d,(W-60,590),extra,14,MUT,anchor="ra")
    ar(d,(40,632),note,16,"#C7C7D1",anchor="la")

    img.save(f"/downloads/souqly-v2-concept-{num}.png")
    print("board", num)
