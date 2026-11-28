#!/usr/bin/env python3
"""Fail the build on a link that points at the page it is on.

A link to the page you are already on is a dead end: it reloads the same page and spends a click
for nothing. They are easy to introduce without noticing, because the text carrying the link often
lives somewhere shared: a FAQ answer or a provider's copy in _data/i18n/en/ is rendered on several
pages, and it is a self-link only on the one page it happens to name.

Every rendered page body (<main id="main-content">) is scanned for an <a> whose href resolves to
that page's own URL. Fragments (#faq) and query strings are not self-links - jumping to a section
of the current page is real navigation - so they are skipped. The English tree only: the other
languages are clones of the same source, so a finding there is the same finding repeated.

The output half of VpnHood.www's tools/check-self-links.py. Its source half checks VpnHood's FAQ
sets, which unwrap a self-link when they render; PaymentHood's FAQ renders every link, so the built
page shows each one and this check sees it.

    python scripts/check-self-links.py [site_dir]      # default: _site

Exit code 1 and a list of findings when anything is wrong, 0 and a summary line when clean.
"""
from __future__ import annotations

import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BODY_START = '<main id="main-content"'
BODY_END = "</main>"
ANCHOR = re.compile(r'<a[^>]+href="([^"]*)"[^>]*>(.*?)</a>', re.S)
TAGS = re.compile(r"<[^>]+>")


def read(path):
    return io.open(path, encoding="utf-8", errors="replace").read()


def text_of(html):
    return re.sub(r"\s+", " ", TAGS.sub("", html)).strip()


def language_dirs():
    """Language codes from _data/languages.yml, read without a YAML parser: they are the
    un-indented keys."""
    codes = set()
    try:
        for line in io.open(os.path.join(ROOT, "_data", "languages.yml"), encoding="utf-8"):
            m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*$", line)
            if m and m.group(1) != "en":
                codes.add(m.group(1))
    except OSError:
        pass
    return codes


def check_output(site_dir):
    skip = language_dirs() | {"assets"}
    findings, scanned = [], 0
    for root, dirs, files in os.walk(site_dir):
        rel = os.path.relpath(root, site_dir).replace("\\", "/")
        if rel.split("/")[0] in skip:
            dirs[:] = []
            continue
        if "index.html" not in files:
            continue
        html = read(os.path.join(root, "index.html"))
        if BODY_START not in html or BODY_END not in html:
            continue  # a redirect stub, or a page without the shared body
        scanned += 1
        url = "/" if rel == "." else "/" + rel + "/"
        start = html.index(BODY_START)
        body = html[start:html.index(BODY_END, start)]
        for m in ANCHOR.finditer(body):
            href = m.group(1).split("#")[0].split("?")[0]
            if not href or href.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            if not href.endswith("/"):
                href += "/"
            if href == url:
                findings.append("%s links to itself in its markup, as %r" % (url, text_of(m.group(2))))
    return findings, scanned


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    site_dir = args[0] if args else os.path.join(ROOT, "_site")
    if not os.path.isdir(site_dir):
        sys.exit("no such directory: %s (run `bundle exec jekyll build` first)" % site_dir)
    findings, scanned = check_output(site_dir)
    if findings:
        print("self-link check FAILED")
        for f in findings:
            print("  - " + f)
        print("\nA page must not carry a link to itself. Fix the copy or the template it comes from,")
        print("never _site.")
        sys.exit(1)
    print("self-link check passed: %d page bodies built" % scanned)


if __name__ == "__main__":
    main()
