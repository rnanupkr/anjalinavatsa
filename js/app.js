/* Anjalina Vatsa — storefront logic (no dependencies) */
(function () {
  "use strict";

  var CFG = window.AV_CONFIG;
  var PRODUCTS = window.AV_PRODUCTS;
  var BAG_KEY = "av_enquiry_bag_v1";

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function money(n) { return "₹" + Number(n).toLocaleString("en-IN"); }
  function byId(id) { return PRODUCTS.filter(function (p) { return p.id === id; })[0]; }
  function catLabel(p) { return CFG.categories[p.category] || ""; }

  /* ---------- Image fallback: show a styled placeholder if a photo is missing ---------- */
  function makePlaceholder(label, extraClass) {
    var d = document.createElement("div");
    d.className = "ph" + (extraClass ? " " + extraClass : "");
    d.setAttribute("role", "img");
    d.setAttribute("aria-label", label);
    d.innerHTML = '<span class="ph-mark">AV</span><span class="ph-label">' + esc(label) + "</span>";
    return d;
  }
  function guardImage(img) {
    if (!img || img.dataset.guarded) return;
    img.dataset.guarded = "1";
    var swap = function () {
      if (!img.parentNode) return;
      var label = img.dataset.ph || img.alt || "Anjalina Vatsa";
      img.replaceWith(makePlaceholder(label, img.className));
    };
    if (img.complete && img.naturalWidth === 0 && img.getAttribute("src")) swap();
    else img.addEventListener("error", swap, { once: true });
  }
  function guardAll(root) { $$("img", root).forEach(guardImage); }

  /* ---------- Toast ---------- */
  var toastTimer;
  function toast(msg) {
    var t = $("#toast");
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove("show"); }, 2400);
  }

  /* ---------- Bag state ---------- */
  var bag = [];
  try { bag = JSON.parse(localStorage.getItem(BAG_KEY)) || []; } catch (e) { bag = []; }
  bag = bag.filter(function (i) { return byId(i.id) && CFG.sizes.indexOf(i.size) > -1 && i.qty > 0; });

  function saveBag() { try { localStorage.setItem(BAG_KEY, JSON.stringify(bag)); } catch (e) { /* storage unavailable */ } }
  function bagCount() { return bag.reduce(function (n, i) { return n + i.qty; }, 0); }
  function bagTotal() { return bag.reduce(function (n, i) { return n + byId(i.id).price * i.qty; }, 0); }

  function addToBag(id, size) {
    var found = bag.filter(function (i) { return i.id === id && i.size === size; })[0];
    if (found) found.qty += 1; else bag.push({ id: id, size: size, qty: 1 });
    saveBag(); renderBag();
    var cnt = $("#bagCount");
    cnt.classList.remove("bump"); void cnt.offsetWidth; cnt.classList.add("bump");
    toast("Added to your enquiry bag");
  }

  function renderBag() {
    $("#bagCount").textContent = bagCount();
    var host = $("#cartItems");
    var foot = $("#drawerFoot");
    if (!bag.length) {
      host.innerHTML = '<div class="drawer-empty"><b>Your bag is empty</b>Choose a product and size to begin.</div>';
      foot.hidden = true;
      return;
    }
    foot.hidden = false;
    host.innerHTML = bag.map(function (item, idx) {
      var p = byId(item.id);
      return '<div class="cartitem">' +
        '<div class="thumb"><img src="' + esc(p.image) + '" alt="" data-ph="' + esc(p.name) + '" /></div>' +
        "<div><strong>" + esc(p.name) + "</strong><small>Size " + item.size + " · " + money(p.price) + "</small>" +
        '<div class="qty"><button type="button" data-dec="' + idx + '" aria-label="Decrease quantity">−</button>' +
        "<span>" + item.qty + '</span><button type="button" data-inc="' + idx + '" aria-label="Increase quantity">+</button></div></div>' +
        '<div class="line">' + money(p.price * item.qty) +
        '<button type="button" class="remove" data-remove="' + idx + '">Remove</button></div></div>';
    }).join("");
    $("#cartTotal").textContent = money(bagTotal());
    guardAll(host);
  }

  /* ---------- Drawer & modal helpers ---------- */
  var overlay = $("#overlay"), drawer = $("#drawer"), modal = $("#modal");
  drawer.inert = true;
  var lastFocus = null;

  function openBag() {
    lastFocus = document.activeElement;
    overlay.hidden = false;
    requestAnimationFrame(function () { overlay.classList.add("show"); drawer.classList.add("open"); });
    drawer.inert = false;
    drawer.setAttribute("aria-hidden", "false");
    document.body.classList.add("locked");
    setTimeout(function () { $("#closeBag").focus(); }, 60);
  }
  function closeBag() {
    drawer.classList.remove("open");
    overlay.classList.remove("show");
    drawer.inert = true;
    drawer.setAttribute("aria-hidden", "true");
    document.body.classList.remove("locked");
    setTimeout(function () { if (!drawer.classList.contains("open")) overlay.hidden = true; }, 350);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  var qvProduct = null, qvSize = null;
  function openQuickView(id) {
    var p = byId(id);
    if (!p) return;
    qvProduct = p;
    qvSize = picked[id] || null;
    lastFocus = document.activeElement;
    $("#qvCat").textContent = "Anjalina Vatsa · " + catLabel(p);
    $("#qvName").textContent = p.name;
    $("#qvPrice").textContent = money(p.price);
    var img = $("#qvImg");
    img.innerHTML = '<img src="' + esc(p.image) + '" alt="' + esc(p.name) + '" data-ph="' + esc(p.name) + '" />';
    guardAll(img);
    renderQvSizes();
    modal.hidden = false;
    requestAnimationFrame(function () { modal.classList.add("show"); });
    document.body.classList.add("locked");
    setTimeout(function () { $("#closeModal").focus(); }, 60);
  }
  function renderQvSizes() {
    $("#qvSizes").innerHTML = CFG.sizes.map(function (s) {
      return '<button type="button" class="size' + (qvSize === s ? " selected" : "") + '" data-qvsize="' + s + '">' + s + "</button>";
    }).join("");
  }
  function closeQuickView() {
    modal.classList.remove("show");
    document.body.classList.remove("locked");
    setTimeout(function () { modal.hidden = true; }, 300);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  /* ---------- WhatsApp ---------- */
  function openWhatsApp(text) {
    window.open("https://wa.me/" + CFG.whatsapp + "?text=" + encodeURIComponent(text), "_blank", "noopener");
  }
  function enquire(p, size) {
    openWhatsApp("Hello Anjalina Vatsa Fashion Studio. I would like to enquire about " + p.name +
      " (Size: " + (size || "Please advise") + "), listed at " + money(p.price) +
      ". Please confirm availability and delivery details.");
  }

  /* ---------- Shop rendering ---------- */
  var state = { filter: "all", query: "", sort: "featured" };
  var picked = {}; // productId -> size

  function visibleProducts() {
    // Every search word must match the start of a word in the name/category ("red" will not match "Tiered")
    var tokens = state.query.trim().toLowerCase().split(/\s+/).filter(Boolean);
    var list = PRODUCTS.filter(function (p) {
      var okCat = state.filter === "all" || p.category === state.filter;
      var words = (p.name + " " + catLabel(p)).toLowerCase().split(/[^a-z0-9]+/);
      var okQ = tokens.every(function (t) {
        return words.some(function (w) { return w.indexOf(t) === 0; });
      });
      return okCat && okQ;
    });
    if (state.sort === "low") list.sort(function (a, b) { return a.price - b.price; });
    if (state.sort === "high") list.sort(function (a, b) { return b.price - a.price; });
    if (state.sort === "name") list.sort(function (a, b) { return a.name.localeCompare(b.name); });
    return list;
  }

  function renderProducts() {
    var host = $("#products");
    var list = visibleProducts();
    host.innerHTML = list.map(function (p, i) {
      return '<article class="card" style="animation-delay:' + Math.min(i, 8) * 45 + 'ms">' +
        '<button type="button" class="cardimg" data-quick="' + p.id + '" aria-label="Quick view: ' + esc(p.name) + '">' +
        '<span class="badge">' + esc(catLabel(p)) + "</span>" +
        '<img src="' + esc(p.image) + '" alt="' + esc(p.name) + '" width="600" height="800" loading="lazy" data-ph="' + esc(p.name) + '" />' +
        '<span class="quick">Quick View</span></button>' +
        '<div class="cardbody"><small>Anjalina Vatsa · ' + esc(catLabel(p)) + "</small>" +
        "<h3>" + esc(p.name) + "</h3>" +
        '<div class="price">' + money(p.price) + "</div>" +
        '<div class="available">● Available</div>' +
        '<div class="sizes" role="group" aria-label="Choose size for ' + esc(p.name) + '">' +
        CFG.sizes.map(function (s) {
          return '<button type="button" class="size' + (picked[p.id] === s ? " selected" : "") +
            '" data-product="' + p.id + '" data-size="' + s + '">' + s + "</button>";
        }).join("") + "</div>" +
        '<div class="cardbuttons"><button type="button" data-add="' + p.id + '">Add to Bag</button>' +
        '<button type="button" class="secondary" data-enquire="' + p.id + '">Enquire</button></div></div></article>';
    }).join("");
    guardAll(host);
    $("#emptyState").hidden = list.length > 0;
    $("#resultCount").textContent = list.length + (list.length === 1 ? " piece" : " pieces");
  }

  function needSize(id) {
    var btns = $$('.size[data-product="' + id + '"]');
    btns.forEach(function (b) { b.classList.remove("shake"); void b.offsetWidth; b.classList.add("shake"); });
    toast("Please select a size first");
  }

  $("#products").addEventListener("click", function (e) {
    var t = e.target.closest("button");
    if (!t) return;
    if (t.dataset.size) {
      var pid = Number(t.dataset.product);
      picked[pid] = t.dataset.size;
      $$('.size[data-product="' + pid + '"]').forEach(function (b) { b.classList.toggle("selected", b === t); });
      return;
    }
    if (t.dataset.add) {
      var id = Number(t.dataset.add);
      if (!picked[id]) return needSize(id);
      return addToBag(id, picked[id]);
    }
    if (t.dataset.enquire) {
      var p = byId(Number(t.dataset.enquire));
      return enquire(p, picked[p.id]);
    }
    if (t.dataset.quick) openQuickView(Number(t.dataset.quick));
  });

  $$(".filter").forEach(function (b) {
    b.addEventListener("click", function () {
      $$(".filter").forEach(function (x) { x.classList.remove("active"); x.setAttribute("aria-selected", "false"); });
      b.classList.add("active"); b.setAttribute("aria-selected", "true");
      state.filter = b.dataset.filter;
      renderProducts();
    });
  });
  $("#searchBox").addEventListener("input", function (e) { state.query = e.target.value; renderProducts(); });
  $("#sortBox").addEventListener("change", function (e) { state.sort = e.target.value; renderProducts(); });

  /* ---------- Quick view events ---------- */
  $("#qvSizes").addEventListener("click", function (e) {
    var b = e.target.closest("[data-qvsize]");
    if (!b) return;
    qvSize = b.dataset.qvsize;
    picked[qvProduct.id] = qvSize;
    renderQvSizes();
    $$('.size[data-product="' + qvProduct.id + '"]').forEach(function (x) { x.classList.toggle("selected", x.dataset.size === qvSize); });
  });
  $("#qvAdd").addEventListener("click", function () {
    if (!qvSize) { toast("Please select a size first"); return; }
    addToBag(qvProduct.id, qvSize);
  });
  $("#qvEnquire").addEventListener("click", function () { enquire(qvProduct, qvSize); });
  $("#closeModal").addEventListener("click", closeQuickView);
  modal.addEventListener("click", function (e) { if (e.target === modal) closeQuickView(); });

  /* ---------- Bag events ---------- */
  $("#openBag").addEventListener("click", openBag);
  $("#closeBag").addEventListener("click", closeBag);
  overlay.addEventListener("click", closeBag);
  $("#cartItems").addEventListener("click", function (e) {
    var t = e.target.closest("button");
    if (!t) return;
    var idx;
    if (t.dataset.inc !== undefined) { bag[Number(t.dataset.inc)].qty += 1; }
    else if (t.dataset.dec !== undefined) {
      idx = Number(t.dataset.dec);
      bag[idx].qty -= 1;
      if (bag[idx].qty <= 0) bag.splice(idx, 1);
    } else if (t.dataset.remove !== undefined) { bag.splice(Number(t.dataset.remove), 1); }
    else return;
    saveBag(); renderBag();
  });
  $("#clearBag").addEventListener("click", function () { bag = []; saveBag(); renderBag(); toast("Bag cleared"); });
  $("#checkout").addEventListener("click", function () {
    if (!bag.length) { toast("Your enquiry bag is empty"); return; }
    var name = $("#bagName").value.trim();
    var city = $("#bagCity").value.trim();
    var lines = bag.map(function (i) {
      var p = byId(i.id);
      return "• " + p.name + " — Size " + i.size + " × " + i.qty + " — " + money(p.price * i.qty);
    }).join("\n");
    var msg = "Hello Anjalina Vatsa Fashion Studio, I would like to enquire/order these items:\n" + lines +
      "\n\nEstimated total: " + money(bagTotal());
    if (name) msg += "\nName: " + name;
    if (city) msg += "\nDelivery city / pincode: " + city;
    msg += "\n\nPlease confirm availability and delivery details.";
    openWhatsApp(msg);
  });

  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (!modal.hidden) closeQuickView();
    else if (drawer.classList.contains("open")) closeBag();
    closeMenu();
  });

  /* ---------- Contact form ---------- */
  $("#contactForm").addEventListener("submit", function (e) {
    e.preventDefault();
    var name = $("#cName"), msg = $("#cMessage");
    var ok = true;
    [name, msg].forEach(function (f) {
      var bad = !f.value.trim();
      f.classList.toggle("invalid", bad);
      if (bad) ok = false;
    });
    if (!ok) { toast("Please add your name and a short message"); return; }
    var lines = ["Hello Anjalina Vatsa,", "Name: " + name.value.trim()];
    if ($("#cEmail").value.trim()) lines.push("Email: " + $("#cEmail").value.trim());
    if ($("#cPhone").value.trim()) lines.push("Phone: " + $("#cPhone").value.trim());
    if ($("#cInterest").value) lines.push("Interested in: " + $("#cInterest").value);
    lines.push("", msg.value.trim());
    openWhatsApp(lines.join("\n"));
  });
  $$("[data-interest]").forEach(function (a) {
    a.addEventListener("click", function () { $("#cInterest").value = a.dataset.interest; });
  });

  /* ---------- Navigation: menu, scrolled header, active link, back-to-top ---------- */
  var header = $("#siteHeader"), menuBtn = $("#menuBtn"), nav = $("#mainNav");
  function closeMenu() { nav.classList.remove("open"); menuBtn.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
  menuBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    menuBtn.classList.toggle("open", open);
    menuBtn.setAttribute("aria-expanded", String(open));
    if (open) header.classList.add("scrolled");
  });
  $$("#mainNav a").forEach(function (a) { a.addEventListener("click", closeMenu); });
  function onScroll() { header.classList.toggle("scrolled", window.scrollY > 40 || nav.classList.contains("open")); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  $("#toTop").addEventListener("click", function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: "smooth" }); });

  if ("IntersectionObserver" in window) {
    var links = $$("#mainNav a");
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          links.forEach(function (l) { l.classList.toggle("active", l.getAttribute("href") === "#" + en.target.id); });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    $$("main section[id]").forEach(function (s) { spy.observe(s); });

    var rev = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); rev.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    $$(".reveal").forEach(function (el, i) {
      el.style.transitionDelay = (i % 4) * 90 + "ms";
      rev.observe(el);
    });
  } else {
    $$(".reveal").forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Init ---------- */
  $("#year").textContent = new Date().getFullYear();
  guardAll(document);
  renderProducts();
  renderBag();
})();
