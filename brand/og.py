# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H = 1200,630
BG=(8,8,10); PAPER=(244,244,247); MUT=(156,156,168); OR=(255,107,61)
img = Image.new("RGB",(W,H),BG)

# glow
glow = Image.new("RGB",(W,H),(8,8,10))
gd = ImageDraw.Draw(glow)
gd.ellipse([W-620,-260,W+180,420], fill=(90,36,18))
gd.ellipse([-260,H-320,320,H+220], fill=(16,44,30))
glow = glow.filter(ImageFilter.GaussianBlur(120))
img = Image.blend(img, glow, 0.9)

mark = Image.open("icons/icon-512.png").convert("RGBA").resize((190,190), Image.LANCZOS)
img.paste(mark,(96,120),mark)

d = ImageDraw.Draw(img)
LAT="/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
ARR="/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"
ARB="/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"

d.text((320,150),"Souqly", font=ImageFont.truetype(LAT,124), fill=PAPER)
d.text((1120,268),"سوقها", font=ImageFont.truetype(ARB,44), fill=(255,138,92), anchor="ra", direction="rtl", language="ar")
d.text((1120,330),"استشارات وتحليل وتسويق للتجار", font=ImageFont.truetype(ARR,40), fill=PAPER, anchor="ra", direction="rtl", language="ar")
d.text((1120,430),"استشارات · تحليل أرقام الإعلانات · ديزاين صور المنتجات · فويس أوفر",
       font=ImageFont.truetype(ARR,30), fill=MUT, anchor="ra", direction="rtl", language="ar")
d.line([(96,540),(1120,540)], fill=(34,34,42), width=2)
d.text((1120,566),"لتجار الأونلاين في مصر", font=ImageFont.truetype(ARR,28), fill=MUT, anchor="ra", direction="rtl", language="ar")
img.save("icons/og.png", optimize=True)
print("og ok")
