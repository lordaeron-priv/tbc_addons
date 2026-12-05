# Repo-Regeln — tbc_addons

## Konventionen

- **README.md aktuell halten:** Bei jeder Änderung am Addon-Bestand, an `_tools/`
  oder an der Repo-Struktur die README synchron mitziehen (Inventar-Highlights,
  Kompatibilitäts-Abschnitt, Quellenliste).
- **Commits:** deutsch, Conventional-Commits, Identität
  `Hohlhupe-951 <358812234+Hohlhupe-951@users.noreply.github.com>` —
  keine Devin-/KI-Trailer, keine Co-Author-Zeilen.
- **Kompatibilitäts-Workflow für neue Addons:**
  1. 2.4.3-Version beschaffen (keine 2.5.x/„TBC Classic"-Builds)
  2. TOC `## Interface: 20400` setzen, UTF-8-BOMs entfernen
  3. API-Scan auf post-2.4.3-Aufrufe (`wipe`, `C_*`, `GetAchievement*`, …)
  4. deDE-Locales ergänzen, wo Lücken
  5. Validierung: `_tools/xmlcheck.py`, `luacheck_new.py`, `structcheck.py`
     (Python + `pip install luaparser`)
  6. Bericht in `_docs/` + README + Commit aktualisieren

## Bekannte False-Positives der Validierung

- `luaparser` folgt Lua-5.3-Grammatik: unbekannte `\<char>`-Escapes (`\d`,
  `\s`, `\P` in Patterns) sind in Lua 5.1 legal → kein Fehler.
- `Ace2\Changelog-Ace2-r34058.xml` ist kein XML (Changelog-Text).
- `AckisRecipeList\ARLDataminer.lua` ist eine Ruby-Datei (upstream-Artefakt,
  wird nie geladen); Prat `extras/samples/blank-module.lua` sind
  `@DEBUG@`-Templates.
- `BonusScanner\TitanItemBonuses.xml` referenziert Datei im separaten
  `TitanItemBonuses`-Addon — kein Defekt.
