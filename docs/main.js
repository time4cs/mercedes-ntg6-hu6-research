/* Homepage: animated canvas backdrop, count-up stats, mobile menu, language menu */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Animated canvas backdrop (drifting node field) ---------- */
  var canvas = document.getElementById("bgfx");
  if (canvas && !reduce) {
    var ctx = canvas.getContext("2d");
    var w, h, dpr, nodes;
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
    function step() {
      ctx.clearRect(0, 0, w, h);
      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        n.x += n.vx; n.y += n.vy;
        if (n.x < 0 || n.x > w) n.vx *= -1;
        if (n.y < 0 || n.y > h) n.vy *= -1;
      }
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
      requestAnimationFrame(step);
    }
    window.addEventListener("resize", resize);
    resize(); step();
  }

  /* ---------- Count-up stats ---------- */
  function easeOutCubic(t) { return 1 - Math.pow(1 - t, 3); }
  function countUp(el, target, suffix, decimals, duration, delay) {
    setTimeout(function () {
      var start = null;
      function frame(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / duration, 1);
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
    if (reduce) {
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
      stats.forEach(function (el) { io.observe(el); });
    }
  }

  /* ---------- Mobile menu ---------- */
  var burger = document.querySelector(".burger");
  var overlay = document.querySelector(".overlay");
  function closeMenu() { document.body.classList.remove("menu-open"); if (burger) burger.setAttribute("aria-expanded", "false"); }
  function openMenu() { document.body.classList.add("menu-open"); if (burger) burger.setAttribute("aria-expanded", "true"); }
  if (burger) {
    burger.addEventListener("click", function () {
      document.body.classList.contains("menu-open") ? closeMenu() : openMenu();
    });
  }
  if (overlay) overlay.addEventListener("click", closeMenu);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });
  document.querySelectorAll(".sheet a").forEach(function (a) { a.addEventListener("click", closeMenu); });
  window.addEventListener("resize", function () { if (window.innerWidth > 720) closeMenu(); });

  /* ---------- Language menu ---------- */
  var langBtn = document.getElementById("langBtn");
  var langMenu = document.getElementById("langMenu");
  if (langBtn && langMenu) {
    langBtn.addEventListener("click", function (e) { e.stopPropagation(); langMenu.classList.toggle("open"); });
    document.addEventListener("click", function () { langMenu.classList.remove("open"); });
  }
})();
