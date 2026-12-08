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
  function isSet(v){ return !!v && v !== "PLACEHOLDER"; }
  function priceText(v){ return isSet(v) ? "السعر: " + v : "اطلب عرض سعر"; }
  function deliveryText(v){ return isSet(v) ? "مدة التنفيذ: " + v : "بنحدد المدة بعد ما نشوف الشغل"; }
  document.querySelectorAll("[data-price]").forEach(function(el){
    var s = (window.SERVICES||[]).filter(function(x){ return x.slug === el.getAttribute("data-price"); })[0];
    if (s) el.textContent = priceText(s.price);
  });
  document.querySelectorAll("[data-delivery]").forEach(function(el){
    var s = (window.SERVICES||[]).filter(function(x){ return x.slug === el.getAttribute("data-delivery"); })[0];
    if (s) el.textContent = deliveryText(s.delivery);
  });

  /* الفويس أوفر: السعر والمسار بيتغيروا حسب اختيار العميل */
  var voSel = document.getElementById("hasscript"), voPrice = document.getElementById("voPrice");
  var fScript = document.getElementById("f-script"), fProduct = document.getElementById("f-product");
  function voUpdate(){
    if (!voSel) return;
    var vp = (c.voiceover || {base: 300, script: 100});
    var withScript = voSel.value === "no";
    var total = (Number(vp.base) || 300) + (withScript ? (Number(vp.script) || 100) : 0);
    if (voPrice) voPrice.textContent = "السعر: " + total.toLocaleString("ar-EG") + " ج";
    if (fScript) fScript.style.display = withScript ? "none" : "";
    if (fProduct) fProduct.style.display = withScript ? "" : "none";
  }
  if (voSel) { voSel.addEventListener("change", voUpdate); voUpdate(); }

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
  var refEl = document.getElementById("ref"), refName = document.getElementById("refName");
  if (refEl && refName) refEl.addEventListener("change", function(){
    refName.textContent = refEl.files && refEl.files[0] ? "تم اختيار: " + refEl.files[0].name : "";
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
    var product = val("product").trim();
    var script = val("script").trim();
    var hasscript = val("hasscript");
    var link = val("link").trim();
    var pay = val("pay");

    var ok = true;
    ok = bad("f-name", name.length < 2) && ok;
    ok = bad("f-phone", !/^(\+?20)?0?1[0-9]{9}$/.test(phone)) && ok;
    ok = bad("f-details", (details + product + script).length < 10) && ok;
    if (!ok) { var firstBad = form.querySelector(".fld.bad input, .fld.bad textarea"); if (firstBad) firstBad.focus(); return; }

    var shot = fileInput && fileInput.files && fileInput.files[0] ? fileInput.files[0].name : "";
    var refInput = document.getElementById("ref");
    var refShot = refInput && refInput.files && refInput.files[0] ? refInput.files[0].name : "";
    var msg = [
      "طلب جديد من موقع Souqly",
      "الخدمة: " + service,
      "الاسم: " + name,
      "واتساب: " + phone,
      "طريقة الدفع: " + pay,
      "",
      "التفاصيل:",
      details,
      product ? ("\nتفاصيل المنتج:\n" + product) : "",
      script ? ("\nالسكربت:\n" + script) : "",
      (hasscript === "no") ? "السكربت: مش معايا، مطلوب كتابته (+١٠٠ ج)" : "",
      link ? ("\nاللينك: " + link) : "",
      "",
      shot ? ("صورة التحويل: " + shot + " (هبعتها هنا في الشات)") : "صورة التحويل: هبعتها هنا في الشات",
      refShot ? ("الصورة المرجعية: " + refShot) : "",
      "الطلب معلق لحد ما يتم تأكيد التحويل."
    ].filter(function(l){ return l !== ""; }).join("\n");

    var done = document.getElementById("done");
    var doneP = done ? done.querySelector("p") : null;
    function finish(text){
      if (doneP && text) doneP.textContent = text;
      if (done) { done.classList.add("show"); done.scrollIntoView({behavior:"smooth", block:"center"}); }
    }
    function fallbackWhatsApp(){
      var win = window.open(waLink(msg), "_blank");
      if (!win) { var a = document.getElementById("fallbackLink"); if (a) { a.href = waLink(msg); a.textContent = "اضغط هنا لو الواتساب مفتحش"; } }
      finish("لو واتساب مفتحش لوحده، اضغط اللينك اللي فوق. ابعت صورة التحويل في نفس المحادثة، والطلب بيفضل معلق لحد ما أتأكد من التحويل.");
    }

    var endpoint = (c.endpoints && c.endpoints.order) || "";
    if (!endpoint) { fallbackWhatsApp(); return; }

    /* المسار اللي بيشتغل لما الباك-إند يتربط: بيروح للشيت مباشرة، والواتساب بديل لو فشل */
    var payload = {
      name: name, phone: phone, service: service, details: details, product: product, script: script, hasscript: hasscript, link: link, pay: pay,
      page: location.pathname, at: new Date().toISOString(), screenshot: null, ref: null
    };
    var btn = form.querySelector("button[type=submit]");
    var btnLabel = btn ? btn.textContent : "";
    if (btn) { btn.disabled = true; btn.textContent = "بيتبعت..."; }

    var send = function(){
      fetch(endpoint, { method: "POST", mode: "cors", headers: {"Content-Type": "text/plain;charset=utf-8"}, body: JSON.stringify(payload) })
        .then(function(r){ return r.json().catch(function(){ return {ok: r.ok}; }); })
        .then(function(res){
          if (!res || res.ok === false) throw new Error("rejected");
          finish("الطلب وصل. هرد عليك على الواتساب بميعاد التسليم بعد ما أتأكد من التحويل.");
          form.reset();
        })
        .catch(function(){ fallbackWhatsApp(); })
        .then(function(){ if (btn) { btn.disabled = false; btn.textContent = btnLabel; } });
    };

    function readImg(input, key, done){
      if (!input || !input.files || !input.files[0]) { done(); return; }
      var reader = new FileReader();
      reader.onload = function(){
        payload[key] = { name: input.files[0].name, type: input.files[0].type, data: String(reader.result).split(",")[1] || "" };
        done();
      };
      reader.onerror = function(){ done(); };
      reader.readAsDataURL(input.files[0]);
    }
    readImg(fileInput, "screenshot", function(){ readImg(refInput, "ref", send); });
  });
})();
