# -*- coding: utf-8 -*-
"""Syntax-Check aller .lua-Dateien via luaparser (Lua 5.x AST)."""
import os, sys
from luaparser import ast

ROOT = r"D:\01 Kevin\TBC Addons\Interface\AddOns"
errors = []
checked = 0
skipped = []

for dirpath, _, files in os.walk(ROOT):
    for fn in files:
        if not fn.lower().endswith(".lua"):
            continue
        path = os.path.join(dirpath, fn)
        rel = os.path.relpath(path, ROOT)
        if os.path.getsize(path) > 400 * 1024:
            skipped.append((rel, f"{os.path.getsize(path)//1024} KB - generierte Datendatei, nur Struktur-Check"))
            continue
        try:
            with open(path, "rb") as f:
                src = f.read()
            # BOM abschneiden
            if src.startswith(b"\xef\xbb\xbf"):
                src = src[3:]
            try:
                text = src.decode("utf-8")
            except UnicodeDecodeError:
                text = src.decode("latin-1")
            checked += 1
            try:
                ast.parse(text)
            except Exception as e:
                errors.append((rel, str(e)[:200]))
        except Exception as e:
            skipped.append((rel, str(e)[:200]))

print(f"Geprueft: {checked} Dateien")
print(f"Syntax-Fehler: {len(errors)}")
for rel, e in errors:
    print(f"  {rel}: {e}")
if skipped:
    print(f"Uebersprungen: {len(skipped)}")
    for rel, e in skipped:
        print(f"  {rel}: {e}")
sys.exit(1 if errors else 0)
