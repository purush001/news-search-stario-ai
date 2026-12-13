// The theme: the system's, unless the footer toggle saved "light" or "dark".
// Runs in <head> before the body paints, so a saved theme never flashes.
(function () {
  var KEY = "nsai.site.theme";
  var root = document.documentElement;
  var media = window.matchMedia("(prefers-color-scheme: dark)");

  function saved() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  function isDark() {
    var theme = saved();
    return theme ? theme === "dark" : media.matches;
  }

  var initial = saved();
  if (initial) root.setAttribute("data-theme", initial);

  document.addEventListener("DOMContentLoaded", function () {
    var toggle = document.getElementById("theme-toggle");
    if (!toggle) return;
    toggle.checked = isDark();
    toggle.addEventListener("change", function () {
      var theme = toggle.checked ? "dark" : "light";
      root.setAttribute("data-theme", theme);
      try { localStorage.setItem(KEY, theme); } catch (e) { /* private mode */ }
    });
    media.addEventListener("change", function () {
      if (!saved()) toggle.checked = media.matches;
    });
  });
})();
