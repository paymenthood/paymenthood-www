// Right-to-left stylesheets for the Persian and Arabic pages, made as Bootstrap makes its own: RTLCSS
// swaps every left and right of the built CSS. Each _site/assets/css/<name>.css that has anything to
// swap gets a <name>.rtl.css beside it, and every page whose <html> says dir="rtl" links those
// instead, its inline <style> blocks swapped the same way. What RTLCSS must leave as written sits
// between /*! rtl:begin:ignore */ and /*! rtl:end:ignore */ (_sass/theme/_languages.scss).
//
// Runs after scripts/purge-css.mjs, so a twin is as lean as its original, and before
// scripts/version-assets.mjs, which stamps the twins like any other file (npm run purge-css runs all
// three). `jekyll serve` does not run it: preview a right-to-left page from a full build.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import rtlcss from 'rtlcss';

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '_site');
const CSS_DIR = path.join(SITE, 'assets/css');
const MAP = /\/\*# sourceMappingURL=[^*]*\*\/\s*$/;

// A rule already written for right-to-left pages must stay as written: the vendored theme pack's
// `[dir="rtl"], .has-rtl { text-align: right !important }` came out as `left` once swapped, and
// left-aligned every right-to-left page. In the compressed output a rule is `selector{...}`.
const RTL_AWARE = /\[dir=["']?rtl["']?\]|\.has-rtl\b|\.owl-rtl\b/;
const guard = (css) => css.replace(/([^{}]+)(\{[^{}]*\})/g, (m, sel, body) =>
  RTL_AWARE.test(sel) && !sel.trim().startsWith('@') ? `/*rtl:ignore*/${sel}${body}` : m);
const flip = (css) => rtlcss.process(guard(css));

function walk(dir, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(p, out);
    else if (entry.name.endsWith('.html')) out.push(p);
  }
  return out;
}

const twins = new Set();
for (const name of fs.readdirSync(CSS_DIR)) {
  if (!name.endsWith('.css') || name.endsWith('.rtl.css')) continue;
  const css = fs.readFileSync(path.join(CSS_DIR, name), 'utf8').replace(MAP, '');
  const flipped = flip(css);
  if (flipped === css) continue; // nothing directional in it
  fs.writeFileSync(path.join(CSS_DIR, name.replace(/\.css$/, '.rtl.css')), flipped);
  twins.add(name);
}

// href="/assets/css/x.css" as every template writes it, double-quoted, with any query kept.
const LINK = /(href=")\/assets\/css\/([^"?#]+)\.css(\?[^"#]*)?(")/g;
const STYLE = /(<style\b[^>]*>)([\s\S]*?)(<\/style>)/g;
let pages = 0;
for (const file of walk(SITE)) {
  const html = fs.readFileSync(file, 'utf8');
  const root = html.match(/<html\b[^>]*>/i);
  if (!root || !/\bdir="rtl"/i.test(root[0])) continue;
  const out = html
    .replace(LINK, (m, open, name, query = '', close) =>
      twins.has(`${name}.css`) ? `${open}/assets/css/${name}.rtl.css${query}${close}` : m)
    .replace(STYLE, (m, open, css, close) => open + flip(css) + close);
  if (out !== html) {
    fs.writeFileSync(file, out);
    pages++;
  }
}
console.log(`rtl-css: ${twins.size} stylesheets mirrored, ${pages} right-to-left pages pointed at them`);
