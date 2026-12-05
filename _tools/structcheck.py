# -*- coding: utf-8 -*-
"""Struktur-Check aller .lua-Dateien >100KB (generierte Datentabellen):
balancierte Klammern {}, (), [] ausserhalb von Strings/Kommentaren."""
import os, sys

ROOT = r"D:\01 Kevin\TBC Addons\Interface\AddOns"
MAX = 100 * 1024

def check(path):
    src = open(path, "rb").read()
    stack = []
    i, n = 0, len(src)
    line = 1
    pairs = {')': '(', ']': '[', '}': '{'}
    while i < n:
        b = src[i]
        if b == 0x0A:
            line += 1; i += 1; continue
        if b == 0x2D and i + 1 < n and src[i+1] == 0x2D:
            if i + 3 < n and src[i+2] == 0x5B and src[i+3] == 0x5B:
                j = src.find(b"]]", i + 4)
                if j == -1:
                    return f"Zeile {line}: ungeschlossener Block-Kommentar"
                line += src[i:j].count(b"\x0a")
                i = j + 2; continue
            j = src.find(b"\n", i)
            i = n if j == -1 else j
            continue
        if b == 0x5B and i + 1 < n and src[i+1] == 0x5B:
            j = src.find(b"]]", i + 2)
            if j == -1:
                return f"Zeile {line}: ungeschlossener Long-String"
            line += src[i:j].count(b"\x0a")
            i = j + 2; continue
        if b == 0x22 or b == 0x27:
            q = b; i += 1
            closed = False
            while i < n:
                c = src[i]
                if c == 0x5C:
                    i += 2; continue
                if c == q:
                    closed = True; i += 1; break
                if c == 0x0A:
                    return f"Zeile {line}: Zeilenumbruch in String"
                i += 1
            if not closed:
                return f"Zeile {line}: ungeschlossener String"
            continue
        if b in b"([{":
            stack.append((chr(b), line)); i += 1; continue
        if b in b")]}":
            if not stack or stack[-1][0] != pairs[chr(b)]:
                return f"Zeile {line}: unbalanciertes '{chr(b)}'"
            stack.pop(); i += 1; continue
        i += 1
    if stack:
        return f"Ungeschlossene Klammer '{chr(stack[-1][0])}' aus Zeile {stack[-1][1]}"
    return "OK"

bad = []
count = 0
for dp, _, files in os.walk(ROOT):
    for fn in files:
        if not fn.lower().endswith(".lua"): continue
        p = os.path.join(dp, fn)
        if os.path.getsize(p) <= MAX: continue
        count += 1
        r = check(p)
        if r != "OK":
            bad.append((os.path.relpath(p, ROOT), r))
print(f"Grosse Dateien geprueft: {count}")
print(f"Strukturfehler: {len(bad)}")
for r, e in bad: print(f"  {r}: {e}")
sys.exit(1 if bad else 0)
