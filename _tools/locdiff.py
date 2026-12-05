# -*- coding: utf-8 -*-
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

def keys(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    pairs = re.findall(r'\["([^"]+)"\]\s*=\s*"((?:[^"\\]|\\.)*)"', txt)
    pairs += re.findall(r'^\s*([A-Za-z_0-9]+)\s*=\s*"((?:[^"\\]|\\.)*)"', txt, re.M)
    return dict(pairs)

en = keys(sys.argv[1]); de = keys(sys.argv[2])
missing = set(en) - set(de)
print(f"en:{len(en)} de:{len(de)} missing:{len(missing)}")
for k in sorted(missing):
    print(f'{k} = "{en[k]}"')
