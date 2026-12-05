# Erweiterungsbericht — beliebte Original-TBC-Addons für CMaNGOS TBC 2.4.3

**Datum:** 05.12.2026
**Ziel:** WoW-Client 2.4.3 (Build 8606), Interface-Nummer `20400`, Lua 5.1
**Vorgänger-Bericht:** `KOMPATIBILITAETSBERICHT.md` (43 Addon-Ordner, 19.09.2026)
**Ergebnis:** **156 neue Addon-Ordner** in `Interface\AddOns` — Gesamtbestand ~199 Ordner

---

## 1. Ergebnis auf einen Blick

- **156 neue Addon-Ordner** beschafft, extrahiert und konsolidiert (~50 Addon-Projekte inkl. Module).
- **153 TOC-Dateien** auf `## Interface: 20400` normalisiert; **99 UTF-8-BOMs** entfernt.
- **API-Scan:** keine ungeschützten post-2.4.3-APIs; zwei Fundstellen sind bewusste Kompatibilitäts-Checks (Abschnitt 4).
- **deDE-Lücken geschlossen** in HealBot, XPerl, BigWigs/Karazhan, Prat (5 Module), DBM-Modulen.
- **XML-Validierung:** 660 Dateien, nur ein bekannter Nicht-XML-False-Positive (`Ace2\Changelog-Ace2-r34058.xml`).
- **Lua-AST:** keine echten Syntaxfehler; 167 Großdateien (>400 KB Datenbanken) strukturell sauber.
  17 luaparser-Meldungen sind allesamt harmlos: unbekannte `\<char>`-Escapes
  (`\d`, `\s`, `\P` in Patterns/Strings — Lua 5.1 akzeptiert die, luaparser
  folgt der strengeren 5.3-Grammatik), die upstream-Ruby-Datei
  `ARLDataminer.lua` und Prat-Template-Dateien mit `@DEBUG@`-Platzhaltern
  (beide werden vom Client nie geladen).
- **Bagnon-Bereinigung:** gemischte Retail-Module (6.2.4) aus dem Paket entfernt (Abschnitt 3.2).

## 2. Quellen

| Quelle | Addons |
|---|---|
| legacy-wow.com (TBC-Client-Archive, direkte ZIP-Links) | ~54 ZIPs: OmniCC, Bagnon, Quartz, Gatherer+HUD+DB, Prat, sct/sctd, MSBT, XLoot, GearScoreLite, XPerl, Grid, Clique, Decursive, Omen, KLHThreatMeter, BigWigs, DBM (11 Module), AckisRecipeList, HealBot, Gladdy, ItemRack, Outfitter, MoveAnything, Chinchilla, Aloft, MobInfo2, PallyPower, PowerAuras, Capping, FishingBuddy, BankStack, oGlow, ACP, !BugGrabber, !Swatter, DrDamage, EQCompare, ATSW, FocusFrame, ElkBuffBars, DailiesQuestTracker, SellJunk, VendorValues, HuntersHelper, Bongos, AuldLangSyne, LightHeaded (+deDE_Data) |
| GitHub | `shagu/pfQuest` (full-tbc), `Geigerkind/DPSMateTBC`, `Geigerkind/ModifiedPowerAurasTBC`, `Schaka/gladdy`, `laytya/CallOfElements`, `Minnona/AtlasLoot-Enhanced` (komplette Atlas/AtlasLoot/AtlasQuest-Suite), `Shadowed/DRData-1.0` (Gladdy-Lib) |
| GitHub (nachträglich) | **Questie** — TBC-Port aus `laytya/QuestieDev` Branch `QuestieTBC` (TOC: „standalone quest helper for WoW 2.4.3 (TBC)", Interface 20400, Babble-Libs mit deDE) |

## 3. Behobene Defekte

### 3.1 TOC-Metadaten

- 153 TOCs → `## Interface: 20400`; 99 UTF-8-BOMs gestrippt.
- Mojibake-Doppel-BOM in `BigWigs/Libs/LibBabble-Zone-3.0/LibBabble-Zone-3.0.toc` repariert.

### 3.2 Bagnon-Bereinigung

Das legacy-wow-Paket mischte klassisches **Bagnon 1.5.2** mit modernen **6.2.4-Modulen**. Entfernt:

- `Bagnon/common`, `Bagnon/components`, modernes `Bagnon/libs` (nur die von `embeds.xml` referenzierten Ace3-Teile behalten)
- `Bagnon_VoidStorage` komplett — `VOID_STORAGE_*`-Events existieren in 2.4.3 nicht

Behalten: Bagnon-Core, `_Config`, `_Forever`, `_GuildBank`, `_Options`, `_Tooltips`.

### 3.3 XML-Referenzen

- `AckisRecipeList/libs/LibAboutPanel/embeds.xml`: relative Lib-Pfade korrigiert.
- `SellJunk/SellJunk.xml`: tote `Core.lua`-Referenz entfernt.
- `Gladdy/Libs/`: fehlende `DRData-1.0` nachgezogen (GitHub-Submodule werden nicht mitgeliefert), TOC auf 20400.
- `BonusScanner\TitanItemBonuses.xml → TitanItemBonuses.lua`: False Positive — Datei liegt im separaten `TitanItemBonuses`-Addon.
- `Ace2\Changelog-Ace2-r34058.xml`: kein XML (Changelog-Text), bekannter upstream-Defekt.

## 4. API-Scan (post-2.4.3)

| Fund | Bewertung |
|---|---|
| `pfQuest` → `GetMapInfo` | OK — Multi-Client-Kompatibilitätsschicht in `compat/client.lua` |
| `Gladdy` → `UNIT_POWER` | OK — Alias-Handler-Registrierungsmuster |
| `Bagnon_VoidStorage` → `VOID_STORAGE_*` | entfernt (s. 3.2) |

Keine weiteren ungeschützten 3.x-Only-APIs.

## 5. Deutsche Lokalisierung

| Addon | Änderung |
|---|---|
| HealBot | Locale-Datei repariert (stray `0x01`-Bytes entfernt); `HB_SPELL_PATTERN_*` bewusst NICHT übersetzt — Tooltip-Parser-Pattern, falsche Übersetzung bricht HoT-Erkennung; interne `_en`-Debuff-Keys bleiben englisch |
| XPerl | fehlende deDE-Keys ergänzt |
| BigWigs/Karazhan/Malchezaar | fehlende Keys im deDE-Block ergänzt |
| Prat | 5 Module: Presets, ChannelNames, ChatFrames, PlayerNames, Scroll — fehlende deDE-Keys gefüllt |
| DBM-Module | deDE-Lücken geschlossen |
| Prat `AltNames.lua` | ~16 enUS-Import-Strings unübersetzt — bewusst belassen (Datenimport-Strings, kein UI-Text) |

Tools: `_tools/fixhealbot.py`, `_tools/fixprat.py`, `_tools/fixlocale.py`, `_tools/locdiff.py`.

## 6. CMaNGOS-spezifische Hinweise (unverändert aus der Analyse)

- **DBM/BigWigs:** Timer feuern auf Combatlog-Events; ob die Boss-Skripte (ScriptDev2) auf diesem Core die erwarteten Casts/Zeiten produzieren, muss **live** geprüft werden — Empfehlung: zuerst Karazhan-Modul verifizieren.
- **Omen/KLHThreatMeter:** schätzen Threat aus dem Combatlog nach Retail-Theorie — bei geändertem Aggro-Verhalten des Servers zeigen sie Theorie, nicht Server-Realität. Eher Diagnose- als Anpassungsproblem.
- **AH-Scan (bereits dokumentiert):** Massenscan-Tempo ist Server-Timing, kein Addon-Fehler.

## 7. Validierungs-Tools (`_tools/`)

| Skript | Zweck |
|---|---|
| `xmlcheck.py` | XML-Well-Formedness + referenzierte Dateien (strippt `<!-- -->`) |
| `luacheck_new.py` | Lua-AST-Check nur für die neuen Addon-Ordner (schneller Re-Check) |
| `structcheck.py` | Strukturprüfung aller Lua-Dateien >400 KB (167 Datenbank-Dateien) |
| `fixhealbot.py` / `fixprat.py` / `fixlocale.py` / `locdiff.py` | deDE-Key-Ergänzung / Encoding-Reparatur |
| `blockdiff.py` | Locale-Block-Vergleich |

## 8. Offene Punkte

- ~~Questie~~ — gelöst: `laytya/QuestieDev@QuestieTBC` (Interface 20400, 33 Lua-Dateien AST-sauber, keine post-2.4.3-APIs). Hinweis: Quest-Datenbank stammt aus der Vanilla-Ära — Outland-Quests ggf. lückenhaft, Live-Check nötig.
- **Live-Test:** DBM-Karazhan auf dem eigenen Core; Threat-Meter-Divergenz beobachten.
- `_incoming/` (ZIPs) und `_x/` (Extraktionen) sind Staging-Ordner und werden vor dem Commit entfernt.
