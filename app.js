/* Souqly — السلوك المشترك في كل الصفحات */
(function(){
  var c = window.STUDIO || {};
  var num = String(c.whatsapp || "").replace(/[^\d]/g, "");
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
    function val(id){ var el = document.getElementById(id); return el ? el.value : ""; }
    var name = val("name").trim();
    var phone = val("phone").replace(/[^\d+]/g, "");
    var service = val("service");
    var details = val("details").trim();
    var link = val("link").trim();
    var pay = val("pay");

    var ok = true;
    ok = bad("f-name", name.length < 2) && ok;
    ok = bad("f-phone", !/^(\+?20)?0?1[0-9]{9}$/.test(phone)) && ok;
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
      link ? ("\nاللينك: " + link) : "",
      "",
      shot ? ("صورة التحويل: " + shot + " (هبعتها هنا في الشات)") : "صورة التحويل: هبعتها هنا في الشات",
      "الطلب معلق لحد ما يتم تأكيد التحويل."
    ].filter(function(l){ return l !== ""; }).join("\n");

    var win = window.open(waLink(msg), "_blank");
    var done = document.getElementById("done");
    if (done) { done.classList.add("show"); done.scrollIntoView({behavior:"smooth", block:"center"}); }
    if (!win) { var a = document.getElementById("fallbackLink"); if (a) { a.href = waLink(msg); a.textContent = "اضغط هنا لو الواتساب مفتحش"; } }
  });
})();
