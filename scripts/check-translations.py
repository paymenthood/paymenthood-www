#!/usr/bin/env python3
"""Every English string is translated into every language: the check to run before a commit.

Every new or changed string is translated by hand before its commit; CI's vhtranslator (Gemini) is
only the fallback for what was missed (owner, 2026-11-27: "lets use gemini for worse case if we miss
something"). `vhtranslator --show-changes` lists changed English but not a key missing from a
language's file, so this lists both, and exits 1 when:

- a key of _data/i18n/en/<file>.json is missing or empty in a language's file, or that file is missing;
- an English string differs from the English its translations were made from, which
  vh_translator/watches/i18n/<file>.watch.json records per key ("items": key -> English). After
  translating such a key into every language, mark it current with
  `dotnet tool run vhtranslator -- --ignore-changes`, which calls no AI and needs no key.

A key a language has and English no longer has is left alone, as on VpnHood.www. The languages are
those of vh_translator/vhtranslator.json.

    python3 scripts/check-translations.py      # exit 1 with the list of what to translate
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "_data", "i18n")
WATCHES = os.path.join(ROOT, "vh_translator", "watches", "i18n")
SHOW = 12


def read(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    sys.stdout.reconfigure(errors="backslashreplace")
    with open(os.path.join(ROOT, "vh_translator", "vhtranslator.json"), encoding="utf-8") as f:
        langs = json.load(f)["languages"]
    stale, missing, strings = [], {lang: [] for lang in langs}, 0
    for name in sorted(os.listdir(os.path.join(I18N, "en"))):
        if not name.endswith(".json"):
            continue
        stem = name[:-5]
        en = read(os.path.join(I18N, "en", name))
        watch = (read(os.path.join(WATCHES, stem + ".watch.json")) or {}).get("items", {})
        strings += len(en)
        for key, value in en.items():
            if watch.get(key) != value:
                stale.append(f"{stem} {key}")
        for lang in langs:
            target = read(os.path.join(I18N, lang, name)) or {}
            for key, value in en.items():
                if value.strip() and not str(target.get(key, "")).strip():
                    missing[lang].append(f"{stem} {key}")

    gaps = sum(len(v) for v in missing.values())
    if not stale and not gaps:
        print(f"translation check passed: {strings} English strings, every one current and translated "
              f"into all {len(langs)} languages")
        return
    print("translation check FAILED")
    if stale:
        print(f"\n{len(stale)} English strings changed since they were translated: translate each into "
              f"all {len(langs)} languages, then run `dotnet tool run vhtranslator -- --ignore-changes`")
        for s in stale[:SHOW]:
            print("  - " + s)
        if len(stale) > SHOW:
            print(f"  ... and {len(stale) - SHOW} more")
    for lang in langs:
        if missing[lang]:
            print(f"\n{lang}: {len(missing[lang])} strings missing")
            for s in missing[lang][:SHOW]:
                print("  - " + s)
            if len(missing[lang]) > SHOW:
                print(f"  ... and {len(missing[lang]) - SHOW} more")
    sys.exit(1)


if __name__ == "__main__":
    main()
