# -*- coding: utf-8 -*-
"""XML-Wohlgeformtheits-Check + Referenz-Check:
- <Script file=>/<Include file=> Pfade gegen Dateisystem pruefen
- WoW-tolerierte Quirks (fehlendes xmlns) als Warnung, nicht Fehler."""
import os, re, sys
import xml.etree.ElementTree as ET

ROOT = r"D:\01 Kevin\TBC Addons\Interface\AddOns"
errors, warns, checked = [], [], 0
missing_files = []

for dp, _, files in os.walk(ROOT):
    for fn in files:
        if not fn.lower().endswith(".xml"):
            continue
        p = os.path.join(dp, fn)
        rel = os.path.relpath(p, ROOT)
        checked += 1
        src = open(p, "rb").read()
        try:
            txt = src.decode("utf-8-sig")
        except Exception:
            txt = src.decode("latin-1")
        try:
            ET.fromstring(txt)
        except ET.ParseError as e:
            if "unbound prefix" in str(e):
                warns.append((rel, str(e)[:80]))
            else:
                errors.append((rel, str(e)[:120]))
        nocom = re.sub(r'<!--.*?-->', '', txt, flags=re.S)
        for m in re.finditer(r'(?:Script|Include)\s+file\s*=\s*"([^"]+)"', nocom):
            ref = m.group(1).replace("\\", os.sep).replace("/", os.sep)
            if not os.path.exists(os.path.join(dp, ref)):
                missing_files.append((rel, m.group(1)))

print(f"Geprueft: {checked} XML-Dateien")
print(f"Parse-Fehler: {len(errors)}")
for r, e in errors: print(f"  {r}: {e}")
print(f"WoW-tolerierte Warnungen (unbound prefix): {len(warns)}")
print(f"Fehlende referenzierte Dateien: {len(missing_files)}")
for r, f in missing_files: print(f"  {r} -> {f}")
sys.exit(1 if errors or missing_files else 0)
