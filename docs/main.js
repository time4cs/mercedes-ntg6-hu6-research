/* All pages: animated canvas backdrop, count-up stats, mobile menu, language menu */
(function () {
  "use strict";
  var motion = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* ---------- Animated canvas backdrop (drifting node field) ---------- */
  var canvas = document.getElementById("bgfx");
  if (canvas) {
    var ctx = canvas.getContext("2d");
    var w, h, dpr, nodes, raf = 0;
    function resize() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = canvas.clientWidth; h = canvas.clientHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var count = Math.min(90, Math.floor((w * h) / 22000));
      nodes = [];
      for (var i = 0; i < count; i++) {
        nodes.push({ x: Math.random() * w, y: Math.random() * h,
          vx: (Math.random() - 0.5) * 0.25, vy: (Math.random() - 0.5) * 0.25 });
      }
    }
    function draw() {
      ctx.clearRect(0, 0, w, h);
      for (var a = 0; a < nodes.length; a++) {
        for (var b = a + 1; b < nodes.length; b++) {
          var dx = nodes[a].x - nodes[b].x, dy = nodes[a].y - nodes[b].y;
          var d = dx * dx + dy * dy;
          if (d < 16000) {
            var o = 1 - d / 16000;
            ctx.strokeStyle = "rgba(150,180,255," + (o * 0.22) + ")";
            ctx.lineWidth = 1;
            ctx.beginPath(); ctx.moveTo(nodes[a].x, nodes[a].y); ctx.lineTo(nodes[b].x, nodes[b].y); ctx.stroke();
          }
        }
      }
      for (var k = 0; k < nodes.length; k++) {
        ctx.fillStyle = "rgba(190,210,255,0.55)";
        ctx.beginPath(); ctx.arc(nodes[k].x, nodes[k].y, 1.4, 0, Math.PI * 2); ctx.fill();
      }
    }
    function step() {
      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        n.x += n.vx; n.y += n.vy;
        if (n.x < 0 || n.x > w) n.vx *= -1;
        if (n.y < 0 || n.y > h) n.vy *= -1;
      }
      draw();
      raf = requestAnimationFrame(step);
    }
    /* Reduced motion: one still frame, no loop. Follows the setting if it changes. */
    function start() {
      cancelAnimationFrame(raf);
      if (motion.matches) draw(); else step();
    }
    window.addEventListener("resize", function () {
      /* mobile browsers fire resize when the URL bar collapses; keep the field then */
      if (canvas.clientWidth === w && Math.abs(canvas.clientHeight - h) < 120) return;
      resize(); start();
    });
    if (motion.addEventListener) motion.addEventListener("change", start);
    resize(); start();
  }

  /* ---------- Count-up stats ---------- */
  function easeOutCubic(t) { return 1 - Math.pow(1 - t, 3); }
  function countUp(el, target, suffix, decimals, duration, delay) {
    setTimeout(function () {
      var start = null;
      function frame(ts) {
        if (!start) start = ts;
        var p = motion.matches ? 1 : Math.min((ts - start) / duration, 1);
        var v = target * easeOutCubic(p);
        el.textContent = (decimals ? v.toFixed(decimals) : Math.round(v).toLocaleString()) + suffix;
        if (p < 1) requestAnimationFrame(frame);
        else el.textContent = (decimals ? target.toFixed(decimals) : Math.round(target).toLocaleString()) + suffix;
      }
      requestAnimationFrame(frame);
    }, delay);
  }
  var stats = document.querySelectorAll("[data-count]");
  if (stats.length) {
    if (motion.matches) {
      stats.forEach(function (el) {
        el.textContent = (parseFloat(el.dataset.decimals) ? parseFloat(el.dataset.count).toFixed(el.dataset.decimals) : parseInt(el.dataset.count, 10).toLocaleString()) + (el.dataset.suffix || "");
      });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e, idx) {
          if (e.isIntersecting && !e.target.dataset.done) {
            e.target.dataset.done = "1";
            var i = parseInt(e.target.dataset.i || "0", 10);
            countUp(e.target, parseFloat(e.target.dataset.count), e.target.dataset.suffix || "",
              parseInt(e.target.dataset.decimals || "0", 10), 1500 + i * 80, 480 + i * 90);
          }
        });
      }, { threshold: 0.25 });
      stats.forEach(function (el) {
        el.textContent = "0" + (el.dataset.suffix || ""); /* the HTML holds the final value */
        io.observe(el);
      });
    }
  }

  /* ---------- Mobile menu (modal sheet) ---------- */
  var burger = document.querySelector(".burger");
  var overlay = document.querySelector(".overlay");
  var sheet = document.getElementById("navSheet");
  if (burger && overlay && sheet) {
    var isMenuOpen = function () { return document.body.classList.contains("menu-open"); };
    var setMenu = function (open) {
      document.body.classList.toggle("menu-open", open);
      burger.setAttribute("aria-expanded", String(open));
      Array.prototype.forEach.call(document.body.children, function (el) {
        if (el !== sheet && el !== overlay && el.tagName !== "SCRIPT") el.inert = open;
      });
    };
    var closeMenu = function () {
      if (!isMenuOpen()) return;
      setMenu(false);
      burger.focus();
    };
    burger.addEventListener("click", function () {
      setMenu(true);
      (sheet.querySelector("nav a.active") || sheet.querySelector("nav a")).focus();
    });
    overlay.addEventListener("click", closeMenu);
    sheet.querySelector(".sheet-close").addEventListener("click", closeMenu);
    sheet.addEventListener("click", function (e) { if (e.target.closest("a")) closeMenu(); });
    document.addEventListener("keydown", function (e) {
      if (!isMenuOpen()) return;
      if (e.key === "Escape") { closeMenu(); return; }
      if (e.key !== "Tab") return;
      var items = sheet.querySelectorAll("a, button");
      var first = items[0], last = items[items.length - 1], cur = document.activeElement;
      if (e.shiftKey && (cur === first || cur === sheet)) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && cur === last) { e.preventDefault(); first.focus(); }
    });
    /* the burger is hidden on wide screens, so the sheet must not stay open there */
    window.addEventListener("resize", function () {
      if (isMenuOpen() && getComputedStyle(burger).display === "none") setMenu(false);
    });
  }

  /* ---------- Language menu (menu button) ---------- */
  var langBtn = document.getElementById("langBtn");
  var langMenu = document.getElementById("langMenu");
  if (langBtn && langMenu) {
    var langItems = Array.prototype.slice.call(langMenu.querySelectorAll('[role="menuitem"]'));
    var isLangOpen = function () { return langMenu.classList.contains("open"); };
    var setLang = function (open) {
      langMenu.classList.toggle("open", open);
      langBtn.setAttribute("aria-expanded", String(open));
    };
    var openLang = function () {
      setLang(true);
      (langMenu.querySelector(".active") || langItems[0]).focus();
    };
    langBtn.addEventListener("click", function () { if (isLangOpen()) setLang(false); else openLang(); });
    langBtn.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); openLang(); }
    });
    langMenu.addEventListener("click", function (e) { if (e.target.closest("a")) setLang(false); });
    langMenu.addEventListener("keydown", function (e) {
      var i = langItems.indexOf(document.activeElement), n = langItems.length, to = -1;
      if (e.key === "ArrowDown") to = (i + 1) % n;
      else if (e.key === "ArrowUp") to = (i - 1 + n) % n;
      else if (e.key === "Home") to = 0;
      else if (e.key === "End") to = n - 1;
      else if (e.key === " " && i > -1) { e.preventDefault(); langItems[i].click(); return; }
      /* hand focus back to the button first, so Tab continues from there */
      else if (e.key === "Tab") { langBtn.focus(); setLang(false); return; }
      if (to > -1) { e.preventDefault(); langItems[to].focus(); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && isLangOpen()) { setLang(false); langBtn.focus(); }
    });
    document.addEventListener("click", function (e) {
      if (isLangOpen() && !langMenu.contains(e.target) && !langBtn.contains(e.target)) setLang(false);
    });
  }
})();
