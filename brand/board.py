# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BG="#08080A"; PAPER="#F4F4F7"; MUT="#9C9CA8"; OR="#FF6B3D"; SURF="#111114"; LINEC="#22222A"
LATB="/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
ARB="/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
ARR="/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"
MONO="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

def ar(d, xy, s, size, fill, bold=False, anchor=None):
    f = ImageFont.truetype(ARB if bold else ARR, size)
    d.text(xy, s, font=f, fill=fill, direction="rtl", language="ar", anchor=anchor)

concepts = [
 ("01","S Tile","مربع برتقالي وحرف إس غامق","mark-tile.png",
  "أوضح شكل على شاشة صغيرة: الحرف بيبان لحد ١٦ بكسل.",
  [("#FF8A5C","Orange 400"),("#FF5A2B","Orange 600"),("#08080A","Ink 900"),("#F4F4F7","Paper 50")]),
 ("02","S Tag","تاج سعر، إشارة إننا في السوق","mark-tag.png",
  "شكل التاج بيفهمه التاجر على طول، والسيلويت مميز حتى صغير.",
  [("#FF8A5C","Orange 400"),("#FF5A2B","Orange 600"),("#101015","Ink 800"),("#F4F4F7","Paper 50")]),
 ("03","S Ring","أهدى، مناسب لواجهة غامقة","mark-ring.png",
  "الحرف جوه إطار على خلفية غامقة، بيقعد جنب النص من غير ما يشد العين.",
  [("#FF8A5C","Orange 400"),("#FF5A2B","Orange 600"),("#101015","Ink 800"),("#26262F","Line")]),
]

for num, name, arname, mark, note, pal in concepts:
    W,H = 900, 668
    img = Image.new("RGB",(W,H),BG); d = ImageDraw.Draw(img)
    f_num = ImageFont.truetype(LATB, 34)
    f_name= ImageFont.truetype(LATB, 24)
    f_sm  = ImageFont.truetype(MONO, 11)
    f_word= ImageFont.truetype(LATB, 26)

    d.text((40,30),num,font=f_num,fill=OR)
    d.text((88,44),name,font=f_name,fill=PAPER)
    ar(d,(W-40,44),arname,20,PAPER,bold=True,anchor="ra")

    m = Image.open(mark).convert("RGBA")
    big = m.resize((170,170), Image.LANCZOS); img.paste(big,(40,96),big)

    # أحجام صغيرة
    x = 40; y = 276
    for s in (56,32,16):
        t = m.resize((s,s), Image.LANCZOS); img.paste(t,(x,y),t)
        d.text((x, y+s+6), f"{s}px", font=f_sm, fill=MUT); x += s + 36

    # هيدر
    d.rounded_rectangle([40,372,860,438], 16, fill=SURF, outline=LINEC)
    hm = m.resize((30,30), Image.LANCZOS); img.paste(hm,(58,390),hm)
    d.text((100,394),"Souqly",font=f_word,fill=PAPER)
    ar(d,(W-60,402),"سوقها: استشارات وتحليل وتسويق للتجار",15,MUT,anchor="ra")

    # بالِت
    px = 40
    for hexv, label in pal:
        d.rounded_rectangle([px,468,px+74,518], 12, fill=hexv, outline=LINEC)
        d.text((px,526),label,font=f_sm,fill=MUT); d.text((px,540),hexv,font=f_sm,fill=MUT)
        px += 96

    # تايبوغرافي
    d.text((40,558),"URW Gothic Demi", font=ImageFont.truetype(MONO,12), fill=PAPER)
    d.text((40,574),"+ Noto Sans Arabic", font=ImageFont.truetype(MONO,12), fill=PAPER)
    ar(d,(W-60,558),"خط لاتيني هندسي، وخط عربي واحد للنصوص.",14,MUT,anchor="ra")
    ar(d,(W-60,584),"الاتنين موجودين على أندرويد وآيفون من غير تحميل.",14,MUT,anchor="ra")

    ar(d,(40,624),note,16,"#C7C7D1",anchor="la")
    img.save(f"/downloads/souqly-concept-{num}.png")
    print("board", num)
