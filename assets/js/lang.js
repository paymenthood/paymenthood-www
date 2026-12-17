// Keeps the language a visitor picks in the selector (data-ph-lang) in localStorage("ph_lang"), as
// VpnHood.www's lang.js; the links themselves already point to the right URL. The switch to that
// language, or on a first visit to the browser's, is inline in _includes/header.html, under the
// hreflang list it reads, so that it happens before the page is drawn.
(function () {
  "use strict";

  document.addEventListener("click", function (ev) {
    var link = ev.target && ev.target.closest ? ev.target.closest("[data-ph-lang]") : null;
    if (!link) return;
    try {
      localStorage.setItem("ph_lang", link.getAttribute("data-ph-lang"));
    } catch (e) {
      /* private mode: the choice just isn't kept */
    }
  });
})();
