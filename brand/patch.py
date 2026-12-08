# -*- coding: utf-8 -*-
import io, re
html = io.open("index.html", encoding="utf-8").read()
logo = io.open("/tmp/lockup_inline.txt", encoding="utf-8").read()

def rep(old, new, count=1):
    global html
    n = html.count(old)
    assert n == count, (n, old[:70])
    html = html.replace(old, new)

# 1) عنوان ووصف
rep("<title>خدمات إعلانات لتجار الأونلاين</title>",
    "<title>Souqly — استشارات وتحليل وتسويق للتجار</title>")
rep('<meta name="description" content="استشارات، تحليل أرقام إعلانات، صور منتجات بالذكاء الاصطناعي، وفويس أوفر — لتجار الأونلاين في مصر.">',
    '<meta name="description" content="Souqly: استشارات في تجارة الإلكترونية، تحليل أرقام الإعلانات، ديزاين صور المنتجات بالذكاء الاصطناعي، وفويس أوفر لتجار الأونلاين في مصر.">')

# 2) أيقونات + مشاركة واتساب
rep('<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icons/icon-192.png">',
    '<link rel="manifest" href="manifest.webmanifest">\n'
    '<link rel="icon" href="icons/favicon.svg" type="image/svg+xml">\n'
    '<link rel="apple-touch-icon" href="icons/apple-touch-icon-180.png">\n'
    '<meta property="og:type" content="website">\n'
    '<meta property="og:site_name" content="Souqly">\n'
    '<meta property="og:title" content="Souqly — استشارات وتحليل وتسويق للتجار">\n'
    '<meta property="og:description" content="استشارات، تحليل أرقام إعلانات، ديزاين صور منتجات بالذكاء الاصطناعي، وفويس أوفر لتجار الأونلاين في مصر.">\n'
    '<meta property="og:image" content="https://sameh324-spec.github.io/sameh-studio/icons/og.png">\n'
    '<meta property="og:url" content="https://sameh324-spec.github.io/sameh-studio/">\n'
    '<meta name="twitter:card" content="summary_large_image">')
rep('<meta name="apple-mobile-web-app-title" content="إعلانات">',
    '<meta name="apple-mobile-web-app-title" content="Souqly">')

# 3) الإعدادات
rep('''window.STUDIO = {
  name: "اسم الاستوديو",                                                  /* ← 1) اسم الاستوديو */
  whatsapp: "201000000000",                                              /* ← 2) رقم واتساب بكود الدولة، من غير + ولا مسافات */
  waText: "السلام عليكم، جاي من الموقع وبخصوص إعلاناتي"                    /* ← 3) أول رسالة بتتكتب لوحدها */
};''',
'''window.STUDIO = {
  name: "Souqly",                        /* ← 1) اسم الاستوديو (اللاتيني) */
  nameAr: "سوقها",                       /* ← 2) الاسم العربي */
  tagline: "استشارات وتحليل وتسويق للتجار", /* ← 3) الوصف اللي تحت الاسم */
  whatsapp: "201000000000",              /* ← 4) رقم واتساب بكود الدولة، من غير + ولا مسافات */
  waText: "السلام عليكم، جاي من الموقع وبخصوص إعلاناتي" /* ← 5) أول رسالة بتتكتب لوحدها */
};''')

# 4) CSS للوجو
rep('.brand .dot{',
    '.brand .logo{height:26px;width:auto;display:block}\n.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}\n.brand .dot{')

# 5) الهيدر
rep('<div class="brand"><span class="dot" aria-hidden="true"></span><span data-studio-name>اسم الاستوديو</span></div>',
    '<div class="brand">' + logo.replace('aria-label="Souqly"', 'aria-hidden="true"') +
    '<span class="sr-only" data-studio-name>Souqly</span></div>')

# 6) الفوتر
rep('''    <span>© <span id="yr">2026</span> <span data-studio-name>اسم الاستوديو</span></span>
    <span>الموقع بيفتح من غير نت بعد أول زيارة</span>''',
'''    <span>© <span id="yr">2026</span> <span data-studio-name>Souqly</span></span>
    <span><span data-studio-ar>سوقها</span> — <span data-studio-tagline>استشارات وتحليل وتسويق للتجار</span></span>
    <span>الموقع بيفتح من غير نت بعد أول زيارة</span>''')

# 7) جافاسكريبت: العنوان + الاسم العربي + الوصف
rep('''  document.querySelectorAll("[data-studio-name]").forEach(function(el){ if (c.name) el.textContent = c.name; });''',
'''  document.querySelectorAll("[data-studio-name]").forEach(function(el){ if (c.name) el.textContent = c.name; });
  document.querySelectorAll("[data-studio-ar]").forEach(function(el){ if (c.nameAr) el.textContent = c.nameAr; });
  document.querySelectorAll("[data-studio-tagline]").forEach(function(el){ if (c.tagline) el.textContent = c.tagline; });''')
rep('''  if (c.name) document.title = c.name + " — خدمات إعلانات للمتاجر";''',
'''  if (c.name) document.title = c.name + (c.tagline ? " — " + c.tagline : "");''')

io.open("index.html","w",encoding="utf-8").write(html)
print("patched, size", len(html.encode()))

m = io.open("manifest.webmanifest", encoding="utf-8").read()
m = m.replace('"name": "خدمات إعلانات للمتاجر"', '"name": "Souqly — استشارات وتحليل وتسويق للتجار"')
m = m.replace('"short_name": "إعلانات"', '"short_name": "Souqly"')
io.open("manifest.webmanifest","w",encoding="utf-8").write(m)

s = io.open("sw.js", encoding="utf-8").read()
s = s.replace('var CACHE = "studio-v1";', 'var CACHE = "souqly-v2";')
s = s.replace('"./icons/icon-192.png",', '"./icons/icon-192.png",\n  "./icons/favicon.svg",')
io.open("sw.js","w",encoding="utf-8").write(s)
print("manifest + sw ok")
