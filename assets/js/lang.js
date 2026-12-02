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

  // English pages say "en-us" (site.lang): only ever switch away from the default language
  var pageLang = (document.documentElement.getAttribute("lang") || "en").toLowerCase();
  if (pageLang.split("-")[0] !== "en") return;

  var override = new URLSearchParams(location.search).get("ph_lang");
  var preferred = (override || getStored() || navigator.language || "").toLowerCase();
  var base = preferred.split("-")[0];
  if (!base || base === "en") return;

  // The whole tag first, as pt-BR has its own pages, then the language alone (zh-TW reads zh)
  var links = document.querySelectorAll('link[rel="alternate"][hreflang]');
  var alternate = null;
  [preferred, base].some(function (want) {
    for (var i = 0; i < links.length; i++)
      if (links[i].getAttribute("hreflang").toLowerCase() === want) return (alternate = links[i]);
    return false;
  });
  if (!alternate || !alternate.href) return;

  setStored(alternate.getAttribute("hreflang")); // remember, so the switch happens at most once per visitor
  location.replace(alternate.href);
})();
