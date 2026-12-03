// DSIT Advent of Code 2026 guide page. No network calls, no tracking. Writes only textContent, never HTML.
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private mode: progress just isn't kept */ } }
  };

  // Theme toggle
  var toggle = document.getElementById("theme-toggle");
  function showTheme() {
    var dark = document.documentElement.classList.contains("is-dark");
    toggle.setAttribute("aria-pressed", String(dark));
    toggle.querySelector("span").textContent = dark ? "Dark" : "Light";
  }
  toggle.addEventListener("click", function () {
    var dark = !document.documentElement.classList.contains("is-dark");
    document.documentElement.classList.toggle("is-dark", dark);
    store.set("aoc-theme", dark ? "dark" : "light");
    showTheme();
  });
  showTheme();

  // Step checklist, kept in this browser
  var boxes = Array.prototype.slice.call(document.querySelectorAll(".step input[type=checkbox]"));
  var fill = document.querySelector(".progress .fill");
  var label = document.getElementById("progress-label");
  var bar = document.querySelector(".progress .track");
  function update() {
    var done = boxes.filter(function (b) { return b.checked; }).length;
    fill.style.width = (100 * done / boxes.length) + "%";
    label.textContent = done + " of " + boxes.length + " steps done";
    bar.setAttribute("aria-valuenow", String(done));
    boxes.forEach(function (b) { b.closest(".step").classList.toggle("done", b.checked); });
  }
  boxes.forEach(function (b) {
    b.checked = store.get("aoc-step-" + b.value) === "1";
    b.addEventListener("change", function () { store.set("aoc-step-" + b.value, b.checked ? "1" : "0"); update(); });
  });
  update();

  // Next puzzle unlock: 05:00 UK time, which is 05:00 UTC in December.
  // Advent of Code has had 12 puzzles since 2025 (1 to 12 December); the DSIT challenge runs to 20 December.
  function unlockMessage(now) {
    var y = now.getUTCFullYear(), d = now.getUTCDate();
    if (now.getUTCMonth() !== 11) return "Puzzles unlock daily from 1 December, at 5am UK time.";
    var lastUnlock = Date.UTC(y, 11, 12, 5, 0, 0);
    if (now.getTime() >= lastUnlock) {
      return d <= 20
        ? "All 12 puzzles are out. The DSIT challenge runs until 20 December, so there's still time to catch up."
        : "The DSIT challenge has finished. All 12 puzzles stay online, so you can keep going at your own pace.";
    }
    var next = Date.UTC(y, 11, d, 5, 0, 0);
    if (next <= now.getTime()) next += 864e5;
    var s = Math.floor((next - now.getTime()) / 1000);
    var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sec = s % 60;
    function two(n) { return (n < 10 ? "0" : "") + n; }
    return "Next puzzle unlocks in " + two(h) + ":" + two(m) + ":" + two(sec) + " (5am UK time).";
  }
  var out = document.getElementById("unlock");
  function tick() { out.textContent = unlockMessage(new Date()); }
  tick(); setInterval(tick, 1000);

  // Terminal walkthrough: types the daily routine, line by line
  // Dated lines: an element with data-ends="YYYY-MM-DD" switches to its data-after text once that UK date has passed.
  // UK time is UTC from November to March, so the switch is at midnight UTC on the following day.
  function isOver(ends, now) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(ends || "");
    if (!m) return false;
    return now.getTime() >= Date.UTC(+m[1], +m[2] - 1, +m[3] + 1, 0, 0, 0);
  }
  Array.prototype.forEach.call(document.querySelectorAll("[data-ends][data-after]"), function (el) {
    if (isOver(el.getAttribute("data-ends"), new Date())) el.textContent = el.getAttribute("data-after");
  });

  var term = document.getElementById("term");
  var lines = [
    ["prompt", "$ python scripts/new_day.py 1"],
    ["muted", "Made solutions/day01/solution.py"],
    ["muted", "Now paste your puzzle input into inputs/day01.txt"],
    ["prompt", "$ python -m pytest solutions/day01"],
    ["ok", "2 passed"],
    ["prompt", "$ git add solutions/day01"],
    ["prompt", "$ git commit -m \"Day 1 part 1\""],
    ["prompt", "$ git push"],
    ["ok", "✓ Pushed. Tests are running on GitHub."]
  ];
  function render(upto, partial) {
    term.textContent = "";
    lines.slice(0, upto).forEach(function (l) {
      var span = document.createElement("span"); span.className = l[0]; span.textContent = l[1] + "\n"; term.appendChild(span);
    });
    if (partial) { var p = document.createElement("span"); p.className = lines[upto][0]; p.textContent = partial; term.appendChild(p); }
    var caret = document.createElement("span"); caret.className = "caret"; caret.setAttribute("aria-hidden", "true"); term.appendChild(caret);
  }
  if (reduce) { render(lines.length); }
  else {
    var li = 0, ci = 0;
    (function type() {
      if (li >= lines.length) { setTimeout(function () { li = 0; ci = 0; type(); }, 5000); return; }
      var text = lines[li][1];
      if (lines[li][0] !== "prompt") { li++; render(li); setTimeout(type, 450); return; }
      ci++; render(li, text.slice(0, ci));
      if (ci >= text.length) { li++; ci = 0; setTimeout(type, 500); } else { setTimeout(type, 38); }
    })();
  }

  // Reveal sections as they scroll in
  var reveals = document.querySelectorAll(".reveal");
  if (!reduce && "IntersectionObserver" in window) {
    document.documentElement.classList.add("js-reveal");   // content stays visible if this script never runs
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: 0.12 });
    reveals.forEach(function (r) { io.observe(r); });
  }

  // Gentle snowfall. Off with reduced motion, paused when the tab is hidden.
  var c = document.querySelector(".snow");
  if (!reduce && c && c.getContext) {
    var ctx = c.getContext("2d"), flakes = [], running = true;
    function size() { c.width = innerWidth; c.height = innerHeight; }
    size(); addEventListener("resize", size);
    for (var i = 0; i < 60; i++) flakes.push({ x: Math.random() * innerWidth, y: Math.random() * innerHeight, r: 1 + Math.random() * 2.4, s: 0.3 + Math.random() * 0.8, d: Math.random() * 6.28 });
    document.addEventListener("visibilitychange", function () { running = !document.hidden; if (running) requestAnimationFrame(draw); });
    function draw() {
      if (!running) return;
      ctx.clearRect(0, 0, c.width, c.height);
      ctx.fillStyle = document.documentElement.classList.contains("is-dark") ? "rgba(255,255,255,.55)" : "rgba(29,78,137,.28)";
      flakes.forEach(function (f) {
        f.y += f.s; f.d += 0.01; f.x += Math.sin(f.d) * 0.3;
        if (f.y > c.height + 5) { f.y = -5; f.x = Math.random() * c.width; }
        ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 6.283); ctx.fill();
      });
      requestAnimationFrame(draw);
    }
    requestAnimationFrame(draw);
  }
})();
