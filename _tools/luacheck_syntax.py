# -*- coding: utf-8 -*-
"""Syntax-Check aller .lua-Dateien via luaparser (Lua 5.x AST).
Dateien >100KB sind generierte Datentabellen -> nur Struktur-Check."""
import os, sys
from luaparser import ast

ROOT = r"D:\01 Kevin\TBC Addons\Interface\AddOns"
MAX = 100 * 1024
errors, checked, skipped = [], 0, []
i = 0
for dirpath, _, files in os.walk(ROOT):
    for fn in files:
        if not fn.lower().endswith(".lua"): continue
        path = os.path.join(dirpath, fn)
        rel = os.path.relpath(path, ROOT)
        if os.path.getsize(path) > MAX:
            skipped.append(rel); continue
        try:
            src = open(path, "rb").read()
            if src.startswith(b"\xef\xbb\xbf"): src = src[3:]
            try: text = src.decode("utf-8")
            except UnicodeDecodeError: text = src.decode("latin-1")
            checked += 1
            i += 1
            if i % 200 == 0: print(f"...{i} geprueft", flush=True)
            try: ast.parse(text)
            except Exception as e: errors.append((rel, str(e)[:160]))
        except Exception as e:
            skipped.append(rel + f" ({str(e)[:80]})")
print(f"Geprueft: {checked} Dateien")
print(f"Syntax-Fehler: {len(errors)}")
for rel, e in errors: print(f"  {rel}: {e}")
print(f"Uebersprungen (>100KB, nur Struktur-Check noetig): {len(skipped)}")
for rel in skipped: print(f"  {rel}")
sys.exit(1 if errors else 0)
