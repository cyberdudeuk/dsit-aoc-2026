// Runs before the page paints, so there is no flash of the wrong theme. Choice is kept in this browser only.
(function () {
  var saved = null;
  try { saved = localStorage.getItem("aoc-theme"); } catch (e) { /* storage blocked: follow the system */ }
  var dark = saved ? saved === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
  document.documentElement.classList.toggle("is-dark", dark);
})();
