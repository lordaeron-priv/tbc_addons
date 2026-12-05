# -*- coding: utf-8 -*-
"""Vergleicht eingebettete AceLocale-Bloecke (RegisterTranslations/NewLocale)
in EINER Datei: fehlende deDE-Keys vs. enUS."""
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

path = sys.argv[1]
txt = open(path, encoding="utf-8", errors="replace").read()
blocks = re.split(r'(?:RegisterTranslations|NewLocale)\("(\w+)"\s*,?\s*(?:function\(\)\s*return)?\s*\{', txt)
data = {}
for i in range(1, len(blocks), 2):
    loc, body = blocks[i], blocks[i+1]
    keys = dict(re.findall(r'\["([^"]+)"\]\s*=\s*"((?:[^"\\]|\\.)*)"', body) +
                re.findall(r'^\s*([A-Za-z_0-9]+)\s*=\s*"((?:[^"\\]|\\.)*)"', body, re.M))
    data.setdefault(loc, {}).update(keys)
en = data.get("enUS") or data.get("enGB") or {}
de = data.get("deDE") or {}
missing = set(en) - set(de)
print(f"{path}: enUS={len(en)} deDE={len(de)} missing={len(missing)}")
for k in sorted(missing):
    print(f'  ["{k}"] = "{en[k]}"')
