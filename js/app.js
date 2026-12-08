/* Anjalina Vatsa — shared site logic for every page (no dependencies) */
(function () {
  "use strict";

  var CFG = window.AV_CONFIG;
  var PRODUCTS = window.AV_PRODUCTS;
  var BAG_KEY = "av_enquiry_bag_v1";
  var LOGO = "assets/av-logo-sm.jpg";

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

  /* ---------- Shared overlays: bag drawer, quick view, toast ---------- */
  document.body.insertAdjacentHTML("beforeend",
    '<div class="overlay" id="overlay" hidden></div>' +
    '<aside class="drawer" id="drawer" aria-label="Your enquiry bag" aria-hidden="true">' +
      '<div class="drawer-head"><h3>Your Enquiry Bag</h3>' +
      '<button type="button" class="icon-btn" id="closeBag" aria-label="Close bag">×</button></div>' +
      '<p class="drawer-note">Your selected pieces and sizes will be sent to the studio, who will confirm your order and delivery details on WhatsApp.</p>' +
      '<div class="drawer-items" id="cartItems"></div>' +
      '<div class="drawer-foot" id="drawerFoot">' +
        '<div class="total-row"><span>Estimated total</span><b id="cartTotal">₹0</b></div>' +
        '<input id="bagName" type="text" placeholder="Your name (optional)" autocomplete="name" />' +
        '<input id="bagCity" type="text" placeholder="Delivery city / pincode (optional)" />' +
        '<button type="button" class="btn btn-gold btn-block" id="checkout">Continue on WhatsApp</button>' +
        '<button type="button" class="textlink clear-btn" id="clearBag">Clear bag</button>' +
      "</div></aside>" +
    '<div class="modal" id="modal" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="qvName" hidden>' +
      '<div class="modal-box">' +
        '<button type="button" class="icon-btn modal-close" id="closeModal" aria-label="Close">×</button>' +
        '<div class="modal-img" id="qvImg"></div>' +
        '<div class="modal-info"><small id="qvCat"></small><h3 id="qvName"></h3>' +
          '<div class="price" id="qvPrice"></div><div class="available">● Available</div>' +
          '<p class="qv-note">Occasionwear · Sizes XS – XL. Accessories shown in photographs are not included unless specified. Final availability is reconfirmed at order confirmation.</p>' +
          '<div class="sizes" id="qvSizes" role="group" aria-label="Choose size"></div>' +
          '<div class="cardbuttons"><button type="button" id="qvAdd">Add to Bag</button>' +
          '<button type="button" class="secondary" id="qvEnquire">Enquire</button></div>' +
        "</div></div></div>" +
    '<div class="toast" id="toast" role="status" aria-live="polite"></div>'
  );

  /* ---------- Image fallback: AV emblem placeholder when a photo is missing ---------- */
  function makePlaceholder(label, extraClass) {
    var d = document.createElement("div");
    d.className = "ph" + (extraClass ? " " + extraClass : "");
    d.setAttribute("role", "img");
    d.setAttribute("aria-label", label);
    d.innerHTML = '<img class="ph-logo" src="' + LOGO + '" alt="" width="140" height="140" />' +
      '<span class="ph-label">' + esc(label) + "</span>";
    return d;
  }
  function guardImage(img) {
    if (!img || img.dataset.guarded || img.classList.contains("ph-logo")) return;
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

  /* ---------- WhatsApp ---------- */
  function openWhatsApp(text) {
    window.open("https://wa.me/" + CFG.whatsapp + "?text=" + encodeURIComponent(text), "_blank", "noopener");
  }
  function enquire(p, size) {
    openWhatsApp("Hello Anjalina Vatsa Fashion Studio. I would like to enquire about " + p.name +
      " (Size: " + (size || "Please advise") + "), listed at " + money(p.price) +
      ". Please confirm availability and delivery details.");
  }
  $$("[data-wa]").forEach(function (el) {
    el.addEventListener("click", function (e) { e.preventDefault(); openWhatsApp(el.dataset.wa); });
  });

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
      host.innerHTML = '<div class="drawer-empty"><b>Your bag is empty</b>Choose a piece and size in the <a href="fashion-studio.html">Fashion Studio</a> to begin.</div>';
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

  /* ---------- Drawer & modal ---------- */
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

  var picked = {}; // productId -> size
  var qvProduct = null, qvSize = null;
  function syncSizeButtons(id) {
    $$('.size[data-product="' + id + '"]').forEach(function (b) { b.classList.toggle("selected", b.dataset.size === picked[id]); });
  }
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
    modal.setAttribute("aria-hidden", "false");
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
    modal.setAttribute("aria-hidden", "true");
    document.body.classList.remove("locked");
    setTimeout(function () { modal.hidden = true; }, 300);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  $("#qvSizes").addEventListener("click", function (e) {
    var b = e.target.closest("[data-qvsize]");
    if (!b) return;
    qvSize = b.dataset.qvsize;
    picked[qvProduct.id] = qvSize;
    renderQvSizes();
    syncSizeButtons(qvProduct.id);
  });
  $("#qvAdd").addEventListener("click", function () {
    if (!qvSize) { toast("Please select a size first"); return; }
    addToBag(qvProduct.id, qvSize);
  });
  $("#qvEnquire").addEventListener("click", function () { enquire(qvProduct, qvSize); });
  $("#closeModal").addEventListener("click", closeQuickView);
  modal.addEventListener("click", function (e) { if (e.target === modal) closeQuickView(); });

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

  /* ---------- Product grids ([data-products] on any page) ---------- */
  var state = { filter: "all", query: "", sort: "featured" };

  function visibleProducts(host) {
    if (host.dataset.ids) {
      return host.dataset.ids.split(",").map(function (id) { return byId(Number(id)); }).filter(Boolean);
    }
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

  function renderProducts(host) {
    var list = visibleProducts(host);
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
    if (host.id === "products") {
      $("#emptyState").hidden = list.length > 0;
      $("#resultCount").textContent = list.length + (list.length === 1 ? " piece" : " pieces");
    }
  }

  function needSize(id) {
    $$('.size[data-product="' + id + '"]').forEach(function (b) { b.classList.remove("shake"); void b.offsetWidth; b.classList.add("shake"); });
    toast("Please select a size first");
  }

  $$("[data-products]").forEach(function (host) {
    host.addEventListener("click", function (e) {
      var t = e.target.closest("button");
      if (!t) return;
      if (t.dataset.size) {
        var pid = Number(t.dataset.product);
        picked[pid] = t.dataset.size;
        return syncSizeButtons(pid);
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
    renderProducts(host);
  });

  var mainGrid = $("#products");
  if (mainGrid) {
    $$(".filter").forEach(function (b) {
      b.addEventListener("click", function () {
        $$(".filter").forEach(function (x) { x.classList.remove("active"); x.setAttribute("aria-selected", "false"); });
        b.classList.add("active"); b.setAttribute("aria-selected", "true");
        state.filter = b.dataset.filter;
        renderProducts(mainGrid);
      });
    });
    $("#searchBox").addEventListener("input", function (e) { state.query = e.target.value; renderProducts(mainGrid); });
    $("#sortBox").addEventListener("change", function (e) { state.sort = e.target.value; renderProducts(mainGrid); });
  }

  /* ---------- Portfolio gallery filter ---------- */
  var gallery = $("#gallery");
  if (gallery) {
    $$("[data-gallery-filter]").forEach(function (b) {
      b.addEventListener("click", function () {
        $$("[data-gallery-filter]").forEach(function (x) { x.classList.toggle("active", x === b); x.setAttribute("aria-selected", String(x === b)); });
        var f = b.dataset.galleryFilter;
        $$(".tile", gallery).forEach(function (t) { t.hidden = f !== "all" && t.dataset.cat !== f; });
      });
    });
  }

  /* ---------- Contact form ---------- */
  var form = $("#contactForm");
  if (form) {
    var interest = new URLSearchParams(window.location.search).get("interest");
    if (interest) {
      var opt = $$("#cInterest option").filter(function (o) { return o.value === interest; })[0];
      if (opt) $("#cInterest").value = interest;
    }
    form.addEventListener("submit", function (e) {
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
  }

  /* ---------- Navigation: menu, scrolled header, back-to-top ---------- */
  var header = $("#siteHeader"), menuBtn = $("#menuBtn"), nav = $("#mainNav");
  function closeMenu() { nav.classList.remove("open"); menuBtn.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); onScroll(); }
  function onScroll() { header.classList.toggle("scrolled", window.scrollY > 40 || nav.classList.contains("open")); }
  menuBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    menuBtn.classList.toggle("open", open);
    menuBtn.setAttribute("aria-expanded", String(open));
    onScroll();
  });
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  var toTop = $("#toTop");
  if (toTop) toTop.addEventListener("click", function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: "smooth" }); });

  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (!modal.hidden) closeQuickView();
    else if (drawer.classList.contains("open")) closeBag();
    closeMenu();
  });

  /* ---------- Scroll reveal ---------- */
  if ("IntersectionObserver" in window) {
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
  var year = $("#year");
  if (year) year.textContent = new Date().getFullYear();
  guardAll(document);
  renderBag();
})();
