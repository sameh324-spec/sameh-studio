# -*- coding: utf-8 -*-
import io, re, json

html = io.open("index.html", encoding="utf-8").read()

# ── 1) نفصل الـCSS والـJS ──
css = re.search(r"<style>\n(.*?)\n</style>", html, re.S).group(1)
js  = re.search(r"<script>\n\(function\(\)\{\n(.*?)\n\}\)\(\);\n</script>", html, re.S)
js  = js.group(1) if js else None
assert js, "inline app script not found"
logo = io.open("/tmp/lockup_inline.txt", encoding="utf-8").read().replace('aria-label="Souqly"','aria-hidden="true"')

# ── 2) CSS إضافي للفورم ──
css_extra = """
/* ── صفحات الخدمة والفورم ── */
.back{display:inline-block;font-size:13.5px;color:var(--muted);text-decoration:none;margin-bottom:14px}
.back:hover{color:var(--text)}
.price-row{display:flex;flex-wrap:wrap;gap:9px;margin-top:18px}
.ph{
  border:1px dashed rgba(255,107,61,.55);background:rgba(255,107,61,.07);
  border-radius:12px;padding:9px 13px;font-size:13.5px;color:#FFC3AE;font-weight:700
}
.incl{list-style:none;padding:0;margin:14px 0 0;display:grid;gap:9px}
.incl li{display:flex;gap:10px;align-items:flex-start;font-size:15px;color:#C7C7D1}
.incl li::before{content:"";flex:0 0 auto;width:7px;height:7px;border-radius:2px;background:var(--accent);margin-top:9px}
form{margin-top:16px}
.fld{margin-bottom:14px}
.fld label{display:block;font-size:13.5px;font-weight:700;color:#C7C7D1;margin-bottom:7px}
.fld input,.fld textarea,.fld select{
  width:100%;background:#0C0C10;border:1px solid var(--line);border-radius:12px;color:var(--text);
  padding:13px 14px;font-family:inherit;font-size:16px;line-height:1.5
}
.fld textarea{min-height:112px;resize:vertical}
.fld input:focus,.fld textarea:focus,.fld select:focus{outline:none;border-color:rgba(255,107,61,.65)}
.fld.bad input,.fld.bad textarea,.fld.bad select{border-color:rgba(255,122,107,.8)}
.fld input[type=file]{padding:11px;font-size:14px;color:var(--muted)}
.hint{font-size:12.5px;color:var(--muted);margin-top:7px}
.err{display:none;color:#FF8B7A;font-size:12.5px;margin-top:6px}
.fld.bad .err{display:block}
.pay-grid{display:grid;gap:10px;margin-top:14px}
.pay-card{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px}
.pay-card b{display:block;font-size:14.5px;margin-bottom:5px}
.pay-card .val{font-size:14.5px;color:#FFC3AE;font-weight:700}
.pay-card p{font-size:13px;color:var(--muted);margin-top:6px}
.gw{border:1px dashed var(--line);border-radius:14px;padding:12px 14px;font-size:13px;color:var(--muted);margin-top:12px}
.done{display:none;background:rgba(37,211,102,.07);border:1px solid rgba(37,211,102,.35);border-radius:18px;padding:18px}
.done.show{display:block}
.done h3{margin-bottom:6px}
.done p{font-size:14.5px;color:#C7C7D1}
.done a{color:var(--wa);font-weight:800;text-decoration:none}
@media (min-width:700px){ .pay-grid{grid-template-columns:1fr 1fr} }
"""
io.open("style.css","w",encoding="utf-8").write(css + css_extra)

# ── 3) config.js ──
config = '''/* ═════════ الإعدادات — التعديل من هنا وبس ═════════ */
window.STUDIO = {
  name: "Souqly",                            /* ← 1) اسم الاستوديو (اللاتيني) */
  nameAr: "سوقها",                           /* ← 2) الاسم العربي */
  tagline: "استشارات وتحليل وتسويق للتجار",   /* ← 3) الوصف اللي تحت الاسم */
  whatsapp: "201000000000",                  /* ← 4) رقم واتساب بكود الدولة، من غير + ولا مسافات */
  waText: "السلام عليكم، جاي من الموقع وبخصوص إعلاناتي", /* ← 5) أول رسالة بتتكتب لوحدها */
  payments: {
    vodafone: { label: "فودافون كاش", value: "PLACEHOLDER" },   /* ← 6) رقم المحفظة */
    instapay: { label: "إنستاباي", value: "PLACEHOLDER" },      /* ← 7) عنوان إنستاباي */
    gateway: null   /* ← 8) مكان بوابة الدفع بعدين (Paymob / Fawry) — سيبها null دلوقتي */
  }
};

/* الخدمات: السعر ومدة التنفيذ لسه مش متحددين — أي مكان مكتوب فيه PLACEHOLDER بيظهر على الصفحة كده */
window.SERVICES = [
  {
    slug: "consulting", title: "استشارات في تجارة الإلكترونية",
    outcome: "تعرف تبدأ منين، وإيه اللي بيضيّع فلوسك في المتجر قبل ما تصرف على إعلانات.",
    price: "PLACEHOLDER", delivery: "PLACEHOLDER",
    includes: [
      "مراجعة المتجر: صفحة المنتج، الأسعار، الشحن، وطريقة الطلب",
      "قايمة أولويات مكتوبة: إيه اللي يتظبط الأول وإيه اللي يستنى",
      "خطة أول شهر: تجيب إيه، تبيع إيه، وتصرف فين"
    ]
  },
  {
    slug: "ads-analysis", title: "تحليل أرقام الإعلانات",
    outcome: "تشوف أي إعلان بيجيب طلبات وأي واحد بيحرق الميزانية، بالأرقام مش بالإحساس.",
    price: "PLACEHOLDER", delivery: "PLACEHOLDER",
    includes: [
      "قراءة أرقام الحملة: التكلفة، الطلبات، وتكلفة الطلب",
      "تحديد الإعلان اللي بيجيب والإعلان اللي بيحرق",
      "تقرير مختصر بالأرقام والاقتراحات"
    ]
  },
  {
    slug: "product-images", title: "ديزاين صور المنتجات بالذكاء الاصطناعي",
    outcome: "صور منتج تليق بالبراند، بدل صور الموبايل اللي بتخلي العميل يعدّي على الإعلان.",
    price: "PLACEHOLDER", delivery: "PLACEHOLDER",
    includes: [
      "صورة المنتج بخلفية وإضاءة مناسبة للبراند",
      "مقاسات جاهزة للنشر: إعلان ومنشور",
      "ملفات جاهزة للاستخدام على المتجر"
    ]
  },
  {
    slug: "voiceover", title: "فويس أوفر بالذكاء الاصطناعي",
    outcome: "صوت عربي واضح لإعلانك، من غير استوديو ولا ميكروفون ولا مصاريف تسجيل.",
    price: "PLACEHOLDER", delivery: "PLACEHOLDER",
    includes: [
      "فويس أوفر عربي واضح للفيديو",
      "مدة على مقاس الإعلان",
      "ملف صوتي جاهز للمونتاج"
    ]
  }
];
'''
io.open("config.js","w",encoding="utf-8").write(config)

# ── 4) app.js ──
app = '''/* Souqly — السلوك المشترك في كل الصفحات */
(function(){
  var c = window.STUDIO || {};
  var num = String(c.whatsapp || "").replace(/[^\\d]/g, "");
  var base = "https://wa.me/" + num;
  function waLink(text){ return base + (text ? "?text=" + encodeURIComponent(text) : ""); }

  document.querySelectorAll("[data-wa]").forEach(function(a){ a.href = waLink(c.waText || ""); });
  document.querySelectorAll("[data-studio-name]").forEach(function(el){ if (c.name) el.textContent = c.name; });
  document.querySelectorAll("[data-studio-ar]").forEach(function(el){ if (c.nameAr) el.textContent = c.nameAr; });
  document.querySelectorAll("[data-studio-tagline]").forEach(function(el){ if (c.tagline) el.textContent = c.tagline; });
  if (c.name) document.title = document.title.replace("Souqly", c.name);

  var yr = document.getElementById("yr"); if (yr) yr.textContent = new Date().getFullYear();

  /* قيم الدفع: PLACEHOLDER معناها إنها لسه مش متحددة */
  function payVal(v){ return (!v || v === "PLACEHOLDER") ? "لسه مش متحدد" : v; }
  var vf = document.querySelector("[data-pay=vodafone]"); if (vf && c.payments) vf.textContent = payVal(c.payments.vodafone.value);
  var ip = document.querySelector("[data-pay=instapay]"); if (ip && c.payments) ip.textContent = payVal(c.payments.instapay.value);

  /* السعر ومدة التنفيذ */
  function showPrice(v, prefix){
    return (!v || v === "PLACEHOLDER") ? prefix + ": لسه مش متحدد" : prefix + ": " + v;
  }
  document.querySelectorAll("[data-price]").forEach(function(el){
    var s = (window.SERVICES||[]).filter(function(x){ return x.slug === el.getAttribute("data-price"); })[0];
    if (s) el.textContent = showPrice(s.price, "السعر");
  });
  document.querySelectorAll("[data-delivery]").forEach(function(el){
    var s = (window.SERVICES||[]).filter(function(x){ return x.slug === el.getAttribute("data-delivery"); })[0];
    if (s) el.textContent = showPrice(s.delivery, "مدة التنفيذ");
  });

  /* سيرفس ووركر */
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function(){ navigator.serviceWorker.register("sw.js").catch(function(){}); });
  }

  /* زرار التثبيت */
  var box = document.getElementById("installBox"), btn = document.getElementById("installBtn"), x = document.getElementById("installX");
  var deferred = null;
  window.addEventListener("beforeinstallprompt", function(e){ e.preventDefault(); deferred = e; if (box) box.classList.add("show"); });
  if (btn) btn.addEventListener("click", function(){
    if (!deferred) return;
    deferred.prompt();
    deferred.userChoice.then(function(){ deferred = null; if (box) box.classList.remove("show"); });
  });
  if (x) x.addEventListener("click", function(){ if (box) box.classList.remove("show"); });
  window.addEventListener("appinstalled", function(){ if (box) box.classList.remove("show"); });

  /* ── الفورم ── */
  var form = document.getElementById("orderForm");
  if (!form) return;

  var fileInput = document.getElementById("shot");
  var fileName = document.getElementById("shotName");
  if (fileInput && fileName) fileInput.addEventListener("change", function(){
    fileName.textContent = fileInput.files && fileInput.files[0] ? "تم اختيار: " + fileInput.files[0].name : "";
  });

  function bad(id, on){
    var f = document.getElementById(id);
    if (f) f.classList.toggle("bad", !!on);
    return !on;
  }

  form.addEventListener("submit", function(e){
    e.preventDefault();
    var name = form.name.value.trim();
    var phone = form.phone.value.replace(/[^\\d+]/g, "");
    var service = form.service.value;
    var details = form.details.value.trim();
    var link = form.link.value.trim();
    var pay = form.pay.value;

    var ok = true;
    ok = bad("f-name", name.length < 2) && ok;
    ok = bad("f-phone", !/^(\\+?20)?0?1[0-9]{9}$/.test(phone)) && ok;
    ok = bad("f-details", details.length < 10) && ok;
    if (!ok) { var firstBad = form.querySelector(".fld.bad input, .fld.bad textarea"); if (firstBad) firstBad.focus(); return; }

    var shot = fileInput && fileInput.files && fileInput.files[0] ? fileInput.files[0].name : "";
    var msg = [
      "طلب جديد من موقع Souqly",
      "الخدمة: " + service,
      "الاسم: " + name,
      "واتساب: " + phone,
      "طريقة الدفع: " + pay,
      "",
      "التفاصيل:",
      details,
      link ? ("\\nاللينك: " + link) : "",
      "",
      shot ? ("صورة التحويل: " + shot + " (هبعتها هنا في الشات)") : "صورة التحويل: هبعتها هنا في الشات",
      "الطلب معلق لحد ما يتم تأكيد التحويل."
    ].filter(function(l){ return l !== ""; }).join("\\n");

    var win = window.open(waLink(msg), "_blank");
    var done = document.getElementById("done");
    if (done) { done.classList.add("show"); done.scrollIntoView({behavior:"smooth", block:"center"}); }
    if (!win) { var a = document.getElementById("fallbackLink"); if (a) { a.href = waLink(msg); a.textContent = "اضغط هنا لو الواتساب مفتحش"; } }
  });
})();
'''
io.open("app.js","w",encoding="utf-8").write(app)
print("style.css config.js app.js written")
