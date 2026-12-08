# -*- coding: utf-8 -*-
import io

logo = io.open("/tmp/lockup_inline.txt", encoding="utf-8").read().replace('aria-label="Souqly"','aria-hidden="true"')

SERVICES = [
 ("consulting","استشارات في تجارة الإلكترونية",
  "تعرف تبدأ منين، وإيه اللي بيضيّع فلوسك في المتجر قبل ما تصرف على إعلانات.",
  ["مراجعة المتجر: صفحة المنتج، الأسعار، الشحن، وطريقة الطلب",
   "قايمة أولويات مكتوبة: إيه اللي يتظبط الأول وإيه اللي يستنى",
   "خطة أول شهر: تجيب إيه، تبيع إيه، وتصرف فين"],
  "اكتب حالة المتجر: بتبيع إيه، ومن إمتى، وإيه أكتر حاجة مضايقاك."),
 ("ads-analysis","تحليل أرقام الإعلانات",
  "تشوف أي إعلان بيجيب طلبات وأي واحد بيحرق الميزانية، بالأرقام مش بالإحساس.",
  ["قراءة أرقام الحملة: التكلفة، الطلبات، وتكلفة الطلب",
   "تحديد الإعلان اللي بيجيب والإعلان اللي بيحرق",
   "تقرير مختصر بالأرقام والاقتراحات"],
  "اكتب ميزانية الإعلان في اليوم، وعدد الطلبات اللي جالك، ومن إمتى بتعلن."),
 ("product-images","ديزاين صور المنتجات بالذكاء الاصطناعي",
  "صور منتج تليق بالبراند، بدل صور الموبايل اللي بتخلي العميل يعدّي على الإعلان.",
  ["صورة المنتج بخلفية وإضاءة مناسبة للبراند",
   "مقاسات جاهزة للنشر: إعلان ومنشور",
   "ملفات جاهزة للاستخدام على المتجر"],
  "اكتب اسم المنتج، والمقاسات اللي محتاجها، وابعت لينك صور المنتج الحالية."),
 ("voiceover","فويس أوفر بالذكاء الاصطناعي",
  "صوت عربي واضح لإعلانك، من غير استوديو ولا ميكروفون ولا مصاريف تسجيل.",
  ["فويس أوفر عربي واضح للفيديو",
   "مدة على مقاس الإعلان",
   "ملف صوتي جاهز للمونتاج"],
  "اكتب نص الإعلان، والمدة اللي محتاجها، وابعت لينك الفيديو لو موجود."),
]

def page(slug, title, outcome, includes, ph, options):
    incl = "\n".join(f'        <li>{x}</li>' for x in includes)
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} — Souqly</title>
<meta name="description" content="{outcome}">
<meta name="theme-color" content="#08080A">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icons/apple-touch-icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Souqly">
<link rel="stylesheet" href="style.css">
</head>
<body>

<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html">{logo}<span class="sr-only" data-studio-name>Souqly</span></a>
    <a class="mini" data-wa href="#" rel="noopener">واتساب</a>
  </div>
</header>

<main>

<section class="hero">
  <div class="wrap">
    <a class="back" href="index.html">→ كل الخدمات</a>
    <h1>{title}</h1>
    <p class="sub">{outcome}</p>
    <div class="price-row">
      <span class="ph" data-price="{slug}">السعر: لسه مش متحدد</span>
      <span class="ph" data-delivery="{slug}">مدة التنفيذ: لسه مش متحدد</span>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head"><h2>بتاخد إيه</h2></div>
    <ul class="incl">
{incl}
    </ul>
  </div>
</section>

<section id="request">
  <div class="wrap">
    <div class="head"><h2>اطلب الخدمة</h2><p>الطلب بيوصل على واتساب</p></div>
    <form id="orderForm" novalidate>
      <div class="fld" id="f-name">
        <label for="name">الاسم</label>
        <input id="name" name="name" type="text" autocomplete="name" placeholder="اسمك">
        <span class="err">اكتب اسمك</span>
      </div>
      <div class="fld" id="f-phone">
        <label for="phone">رقم الواتساب</label>
        <input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01xxxxxxxxx">
        <span class="err">رقم مصري يبدأ بـ 01</span>
      </div>
      <div class="fld" id="f-service">
        <label for="service">الخدمة</label>
        <select id="service" name="service">{options}</select>
      </div>
      <div class="fld" id="f-details">
        <label for="details">تفاصيل الشغل</label>
        <textarea id="details" name="details" placeholder="{ph}"></textarea>
        <span class="err">اكتب سطرين على الأقل</span>
      </div>
      <div class="fld" id="f-link">
        <label for="link">لينك المادة (اختياري)</label>
        <input id="link" name="link" type="url" placeholder="https://" inputmode="url">
        <p class="hint">لينك الإعلان، صفحة المنتج، أو فولدر عليه الصور والأرقام.</p>
      </div>
      <div class="fld" id="f-shot">
        <label for="shot">صورة التحويل</label>
        <input id="shot" name="shot" type="file" accept="image/*">
        <p class="hint">اختار الصورة هنا، وبعد ما تبعت الطلب ابعتها في نفس محادثة الواتساب — الموقع مش بيرفع ملفات لوحده.</p>
        <p class="hint" id="shotName"></p>
      </div>
      <div class="fld" id="f-pay">
        <label for="pay">هتحوّل إزاي</label>
        <select id="pay" name="pay"><option>فودافون كاش</option></select>
      </div>
      <button class="btn btn-wa" type="submit">ابعت الطلب على واتساب</button>
      <p class="hint">بيفتح واتساب برسالة فيها كل اللي كتبته. الطلب بيفضل معلق لحد ما أتأكد من التحويل.</p>
      <p class="hint"><a id="fallbackLink" href="#" rel="noopener"></a></p>
    </form>
    <div class="done" id="done">
      <h3>الطلب اتجهّز</h3>
      <p>لو واتساب مفتحش لوحده، اضغط اللينك اللي فوق. ابعت صورة التحويل في نفس المحادثة، والطلب بيفضل معلق لحد ما أتأكد من التحويل.</p>
    </div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <div class="head"><h2>إزاي بتستلم شغلك</h2></div>
    <div class="steps">
      <div class="step"><span class="num">١</span><p>تبعت الطلب من الفورم، فيوصلني على واتساب بكل التفاصيل.</p></div>
      <div class="step"><span class="num">٢</span><p>أتأكد من التحويل، وأرد عليك بميعاد التسليم.</p></div>
      <div class="step"><span class="num">٣</span><p>الشغل الجاهز بيوصلك على واتساب.</p></div>
      <div class="step"><span class="num">٤</span><p>أسألك لو محتاج تعديل، وبعدها نقفل الطلب.</p></div>
    </div>
  </div>
</section>

<section id="pay">
  <div class="wrap">
    <div class="head"><h2>الدفع</h2><p>تحويل يدوي في المرحلة دي</p></div>
    <div class="pay-grid">
      <div class="pay-card">
        <b>فودافون كاش</b>
        <span class="val" data-pay="vodafone">01142806755</span>
        <p>حوّل المبلغ على الرقم ده، وصوّر التحويل.</p>
      </div>
    </div>
    <div class="steps" style="margin-top:12px">
      <div class="step"><span class="num">١</span><p>تحوّل المبلغ على فودافون كاش، وتصوّر إيصال التحويل.</p></div>
      <div class="step"><span class="num">٢</span><p>تبعت صورة التحويل في نفس المحادثة، والطلب بيفضل معلق لحد ما أتأكد.</p></div>
    </div>
    <!-- GATEWAY SLOT: هنا بيتحط كود Paymob/Fawry لما يبقى في حساب تاجر. سايبه فاضي بالقصد. -->
    <div class="gw">بوابة دفع أونلاين (Paymob / Fawry): مكانها هنا، ومش مفعّلة دلوقتي.</div>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    <span>© <span id="yr">2026</span> <span data-studio-name>Souqly</span></span>
    <span><span data-studio-ar>سوقها</span> — <span data-studio-tagline>استشارات وتحليل وتسويق للتجار</span></span>
  </div>
</footer>

<script src="config.js"></script>
<script src="app.js"></script>
</body>
</html>
'''

opts = "".join(f'<option{" selected" if False else ""}>{t}</option>' for _, t, _, _, _ in SERVICES)
for slug, title, outcome, includes, ph in SERVICES:
    o = "".join(f'<option{" selected" if s == slug else ""}>{t}</option>' for s, t, _, _, _ in SERVICES)
    io.open(f"{slug}.html","w",encoding="utf-8").write(page(slug, title, outcome, includes, ph, o))
    print("page", slug)
