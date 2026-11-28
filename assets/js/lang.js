// Language preference and switch, as VpnHood.www's lang.js. header.html loads it only once a
// translation exists.
//
// - Choosing a language in the selector (data-ph-lang) stores it in localStorage("ph_lang"); the
//   links already point to the right URL.
// - On English pages only, a visitor whose stored language (or, on a first visit, the browser's
//   language) has a translation of the page is sent to it. The address comes from the page's own
//   <link rel="alternate" hreflang> tags, which exist only when the translation does, so this can
//   never redirect into a 404.
// - A translated page never redirects: Googlebot crawls as en-US, and a redirect away from /fa/...
//   would in effect de-index it.
//
// Preview locally with ?ph_lang=fa.
(function () {
  "use strict";

  var STORAGE_KEY = "ph_lang";

  function getStored() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function setStored(lang) {
    try {
      localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) {
      /* private mode: the choice just isn't kept */
    }
  }

  document.addEventListener("click", function (ev) {
    var link = ev.target && ev.target.closest ? ev.target.closest("[data-ph-lang]") : null;
    if (link) setStored(link.getAttribute("data-ph-lang"));
  });

  var pageLang = (document.documentElement.getAttribute("lang") || "en").toLowerCase();
  if (pageLang !== "en") return; // only ever switch away from the default language

  var override = new URLSearchParams(location.search).get("ph_lang");
  var preferred = override || getStored() || (navigator.language || "").toLowerCase().split("-")[0];
  if (!preferred || preferred === "en") return;

  var alternate = document.querySelector('link[rel="alternate"][hreflang="' + preferred + '"]');
  if (!alternate || !alternate.href) return;

  setStored(preferred); // remember, so the switch happens at most once per visitor
  location.replace(alternate.href);
})();
