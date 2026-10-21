# Kompatibilitätsbericht — TBC-Addons für CMaNGOS TBC 2.4.3

**Datum:** 19.09.2026
**Ziel:** WoW-Client 2.4.3 (Build 8606), Interface-Nummer `20400`, Lua 5.1
**Quelle:** Addon-Archive in `D:\01 Kevin\TBC Addons\`
**Ergebnis-Verzeichnis:** `D:\01 Kevin\TBC Addons\Interface\AddOns\`

---

## 1. Ergebnis auf einen Blick

- **43 Addon-Ordner** konsolidiert und bereit zur Installation.
- **~30 TOC-Dateien** auf `## Interface: 20400` normalisiert, BOMs entfernt.
- **3 strukturelle Lade-Fehler** behoben (verwaiste Auc-Advanced-TOC-Einträge, fehlerhafte Ace3-TOC-Referenzen, ungültige Cartographer3-Modul-Includes).
- **~190 deDE-Übersetzungen** ergänzt/korrigiert (siehe Abschnitt 4).
- **620 Lua-Dateien** AST-geparst: **keine echten Syntaxfehler**.
- **217 XML-Dateien** geprüft: keine defekten UI-Dateien, keine fehlenden referenzierten Dateien.
- **API-Scan** aller Lua-Dateien auf post-2.4.3-APIs: keine ungeschützten 3.x-Only-APIs gefunden; mehrere Fundstellen sind bewusst abgesicherte Kompatibilitäts-Checks (siehe Abschnitt 5).

---

## 2. Konsolidierung (Phase 0)

Aus den 10 Quell-Archiven (ZIP/RAR) wurden die Addon-Ordner extrahiert und Duplikate zusammengeführt:

| Entscheidung | Ergebnis |
|---|---|
| `Ace` (2 identische Kopien) | eine Kopie |
| `Ace2` (2 Kopien, rev. 42108) | eine Kopie; Abweichung nur in `Babble-Zone-2.2.lua` (deDE-Texte) — korrigierte Variante übernommen |
| `Ace3` (2 identische Kopien) | eine Kopie |
| `Auctioneer` (alt, 4.x) | **bewusst ausgeschlossen** — würde mit Auc-Advanced kollidieren |
| `Auc-Advanced`-Suite | komplett übernommen (s. Inventar) |

## 3. Behobene Defekte

### 3.1 TOC-Metadaten

- Alle Top-Level- und eingebetteten `.toc`-Dateien auf `## Interface: 20400` gesetzt
  (Fundstellen u.a. `20000/20100/20200/20300/30000/30300` in Ace, Ace2, Ace3-Libs,
  Auc-Advanced-Suite, BonusScanner, RatingBuster, Recount, Stubby, Titan, WIM).
- **UTF-8-BOMs** aus allen betroffenen TOCs entfernt (WoW 2.4.3 interpretiert
  die erste TOC-Zeile sonst fehlerhaft).

### 3.2 Fehlende/verwaiste Datei-Referenzen

| Datei | Problem | Fix |
|---|---|---|
| `Auc-Advanced\Auc-Advanced.toc` | verwaiste Einträge `CoreLocale.lua` + `CoreReport.lua` (Dateien existieren in dieser 5.0.0-Revision nicht; upstream später entfernt, vgl. norganna-Commit "Fixes ADV-326") | Einträge entfernt; `CoreStrings.lua` (existiert) behalten |
| `Ace3\Ace3.toc` | direkte `.lua`-Referenzen auf Dateien, die nur über die Lib-XML-Struktur existieren | Einträge entfernt; Library-XMLs bleiben zuständig |
| `Cartographer3\modules.xml` | `<Include>` auf `InstancePOIs\`, `Notes\`, `Waypoints\` — diese Ordner sind separate Top-Level-Addons (`Cartographer3_*`), nicht Unterordner | Includes entfernt; Module laden als eigenständige LoadOnDemand-Addons mit Dependency auf `Cartographer3` |

### 3.3 XML-Referenzen

- Alle `<Script file=...>`/`<Include file=...>`-Pfade gegen das Dateisystem geprüft.
- Kommentierte Referenzen (`AceConfigDropdown` in Ace3/Recount) sind keine Defekte.
- `BonusScanner.xml` → `TitanItemBonuses.lua` existiert relativ zum Addon-Ordner (korrekt).

## 4. Deutsche Lokalisierung (Phase 3)

### 4.1 Encoding

| Datei | Problem | Fix |
|---|---|---|
| `WIM\localization\localization.de.lua` | Datei war kein gültiges UTF-8 (Mischung aus Legacy-Bytes und `\ddd`-Escapes) | nach UTF-8 konvertiert; die `\ddd`-Escape-Strings unverändert gelassen (so von WoW 2.4.3 erwartet) |

### 4.2 Fehlende deDE-Übersetzungen — ergänzt

| Datei | Ergänzt |
|---|---|
| `Postal\Locales\deDE.lua` | 2 Einträge (Mausrad-Posteingang, Express-Modul) |
| `Recount\locales\Recount-deDE.lua` | 17 Einträge (Pause, DeathTrack, Recorded Fights, Runic Power u.a.) |
| `Titan\Localization.DE.lua` | 5 Einträge (Bag-Tooltip `USED_SLOTS`, `FREE_SLOTS`, `BACKPACK`, `SHOW_DETAILED`, `OPTIONS_LDB`) |
| `BonusScanner\Localization.DE.lua` | 2 Einträge (`SPELLPOW`, `BONUSSCANNER_SPELLD_LINE2`) |
| `Cartographer3\Localization\deDE.lua` | komplett leere Tabelle gefüllt (11 Einträge: Spieler/Gruppe/Schlachtzug/Klasse/Stufe/Volk/Gilde/Rang/Städte/Zonen/Gruppenkürzel) |
| `QuestHelper\lang_dede.lua` | 2 Einträge (`FILTERED_UNWATCHED`, `MENU_WATCHED_FILTER`) |
| `WIM\localization\localization.de.lua` | 62 Einträge (Optionsfenster, Skinner, W2W, Bindings, MSGBOX) |
| `Ace2\Babble-Zone-2.2\Babble-Zone-2.2.lua` | 21 Zonen ergänzt + 2 Tippfehler korrigiert |
| `Enchantrix\EnxStrings.lua` (deDE) | 15 Einträge (Milling/Inschriftenkunde) |
| `BeanCounter\BeanCounterStrings.lua` (deDE) | 15 Einträge (Datenbank-Wartung, Tooltips, Neutrales AH) |
| `Informant\InfStrings.lua` (deDE) | 17 Einträge (Profile, Berufe: Angeln/Kräuterkunde/Inschriftenkunde/Juwelenschleifen/Reiten) |

### 4.3 Korrigierte Tippfehler

- `Babble-Zone-2.2.lua` (deDE):
  - `Sunnenbrunnenplateau` → `Sonnenbrunnenplateau`
  - `Terasse des Magisters` → `Terrasse der Magister`
  (beides offizielle deDE-Client-Namen aus 2.4.x)

### 4.4 Bewusst unverändert (upstream-Zustand)

- `WIM localization.de.lua`: `WIM_CREDITS`, `WIM_DIDYOUKNOW` sowie
  `WIM_LOCALIZED_FILTER_1..12` (Boss-Emote-Filter) sind **vom Übersetzer
  absichtlich auskommentiert**. Da `localization.lua` (enUS) zuerst lädt,
  greifen dort die englischen Werte — kein Defekt.
- `RatingBuster`, `LibBabble-Spell-3.0`, `Cartographer3_InstancePOIs`:
  alle `= true`-Platzhalter sind auskommentiert — upstream so gelassen,
  Fallback auf Key-Name funktioniert.
- `BtmScan`: besitzt upstream gar kein echtes Locale-System (nur Stub).

### 4.5 Vollständigkeits-Status (deDE)

| Addon/Bibliothek | deDE-Abdeckung |
|---|---|
| Postal | 77/77 ✓ |
| Recount | 384/384 ✓ |
| RatingBuster | 302/302 ✓ |
| Titan | 329/329 ✓ |
| BonusScanner | 133/133 ✓ |
| QuestHelper | 143/143 ✓ |
| WIM | 229/229 relevante Keys ✓ (3 bewusste Ausnahmen s.o.) |
| Cartographer3 | 11/11 ✓ |
| Babble-Zone-2.2 | 186/186 ✓ |
| LibBabble-Zone-3.0 (Ace2 + Cartographer3) | 217/217 bzw. 185/185 ✓ |
| LibBabble-Class/Inventory/Boss-3.0 | vollständig ✓ |
| StatLogic-1.0 (RatingBuster) | vollständige deDE-PatternLocale vorhanden (dt. Tooltip-Parsing funktioniert) |
| Enchantrix / BeanCounter / Informant | je 100 % nach Ergänzung ✓ |
| Auc-Advanced-Module | upstream nur englisch (kein Locale-System in dieser Revision) |

## 5. API-Kompatibilität (Phase 2)

Alle `.lua`-Dateien wurden auf APIs/Events gescannt, die erst nach 2.4.3
eingeführt wurden. Ergebnis: **keine Änderung nötig**.

| Fundstelle | Bewertung |
|---|---|
| `GetAddOnMetadata` | ab 2.x vorhanden — OK |
| `IsLoggedIn` | seit 2.1.0 vorhanden — OK |
| `UnitGUID` | TBC-Standard — OK |
| `ToggleAchievementFrame` (Cartographer3/LibSimpleOptions) | geschützter Feature-Check auf WotLK-Client — wird auf 2.4.3 nicht ausgeführt — OK |
| `GetTalentInfo`, `UNIT_SPELLCAST_SENT` u.a. | in TBC vorhanden — OK |
| „Calendar"-Strings (QuestHelper) | statische Daten, kein API-Aufruf — OK |
| WotLK-Inhalte (Runic Power, SPELLPOW, Northrend) | nur Daten-/Locale-Einträge, keine API-Nutzung — harmlos, für deDE übersetzt |

## 6. Statische Validierung (Phase 4)

### Lua

- **620 von 624 `.lua`-Dateien** mit einem Lua-AST-Parser geparst:
  **0 echte Syntaxfehler.**
- **8 Fundstellen mit „ungültigen" Escapes** (`\.`, `\d`, `\%`, `\u`, `\\P`
  in `Sink-1.0`, `LibSink-2.0`, `Waterfall-1.0` (2×), `LibHealComm-3.0`,
  `CompactUI`/`Searcher*` (Auc-Advanced), `LDBToTitan`):
  In Lua 5.1 wird ein unbekannter Escape als Literalzeichen gespeichert
  (`\.` → `.`), d. h. die Dateien laden fehlerfrei — bewusste Upstream-Quirks,
  **keine Korrektur nötig**.
- **4 generierte Datendateien** zu groß für den Parser (QuestHelper `static.lua`
  20 MB, `BtmPrices.lua` 4,2 MB, `InfData.lua` 1,5 MB, `InfQuests.lua` 1 MB):
  eigener Struktur-Check (Klammer-/String-Balance) → **alle OK**.

### XML

- **217 `.xml`-Dateien** wohlgeformtheits-geprüft.
- 65 Dateien (Norganna `Load.xml`, `SelectBox.xml`, `PanelScroller.xml` u. a.)
  nutzen `<Ui xsi:schemaLocation=...>` **ohne** `xmlns`-Deklaration — identisch
  zu Blizzard-FrameXML der Ära, vom WoW-Parser toleriert. Nach Ergänzung der
  Deklaration sind alle strukturell valide — **kein Defekt**.
- `Ace2\Changelog-Ace2-r34058.xml`: kein XML, sondern SVN-Changelog-Text mit
  falscher Extension; wird von WoW nicht geladen — belassen.

## 7. Bekannte Einschränkungen / Restrisiken

1. **Kein Runtime-Test:** Es stand kein WoW-2.4.3-Client zur Verfügung.
   Lade-Reihenfolgen, Frame-Events, SavedVariables-Migration und
   CMaNGOS-spezifisches Verhalten (Auktionshaus, Post, Inspect) wurden nur
   statisch geprüft.
2. **Optionale Dependencies:** Einige Addons deklarieren optionale Abhängigkeiten,
   die nicht im Paket enthalten sind (z. B. `Waterfall-1.0` für RatingBuster,
   weitere Ace2-UI-Libs für Sink-1.0). Optionale Deps sind unkritisch —
   ohne sie läuft das Addon mit Standard-Verhalten.
3. **Auc-Advanced 5.0.0 (BillyGoat):** Release-Kandidat aus 2008 — im
   Vergleich zum stabilen 4.x-`Auctioneer` deutlich komplexer. Modulare
   Searcher/Statistiken wurden statisch geprüft; Live-Verhalten am AH
   sollte ingame beobachtet werden.
4. **QuestHelper `static.lua`:** Upstream-Datenbank für deDE-Questnamen
   ist nur so vollständig wie die letzte QH-Version (0.x von 2008/2009).
   Unbekannte Quests werden per `WILL_RESET_PATH`/Datenabgleich gelernt.
5. **Koreanisch/Chinesisch-Locale-Dateien** (`koKR`, `zhCN`, `zhTW`)
   wurden nicht inhaltlich geprüft (irrelevant für deDE-Client).

## 8. Installationsanleitung

1. World-of-Warcraft-2.4.3-Client-Ordner öffnen.
2. Inhalt von `D:\01 Kevin\TBC Addons\Interface\AddOns\` **komplett** nach
   `<WoW>\Interface\AddOns\` kopieren (Ordner mitsamt Unterordnern).
3. Vorhandene ältere Versionen dieser Addons vorher aus dem Zielordner
   entfernen (besonders ein evtl. vorhandenes altes `Auctioneer`).
4. Client starten → Charakterauswahl → „Addons" → prüfen, dass alle
   Addons aktiviert und als „veraltet" markierte ggf. mit
   **„Veraltete Addons laden"** aktiviert werden (Interface 20400 ist
   korrekt gesetzt, sollte aber bei leichtem Patch-Mismatch dennoch
   ausgegraut erscheinen).
5. Empfohlener Funktionstest im Spiel:
   - `/titan`, `/wim`, `/qh`, `/recount show`, `/postal` — UI lädt,
     deutsche Texte sichtbar
   - Auktionshaus öffnen → Auc-Advanced-Scan starten (Scan dauert)
   - Karte öffnen → Cartographer3 + InstancePOIs
6. **Wichtig für CMaNGOS:** Der Server stellt alle relevanten
   2.4.3-Pakete bereit; bekannte Addon-/Server-Ecken (AH-Scan-Rate,
   Mail-Polling) hängen vom Server-Timing ab, nicht vom Addon-Code.

## 9. Inventar der installierten Addons

**Basis-Libraries:** Ace, Ace2, Ace3
**Auc-Advanced-Suite:** Auc-Advanced, Auc-Filter-Basic, Auc-ScanData,
Auc-Stat-Classic, Auc-Stat-Histogram, Auc-Stat-Purchased, Auc-Stat-Simple,
Auc-Stat-StdDev, BeanCounter, BtmScan, Enchantrix, EnhTooltip, Informant, Stubby
**Einzel-Addons:** BonusScanner, Cartographer3 (+ InstancePOIs, Notes,
Waypoints), Postal, QuestHelper, RatingBuster, Recount, Titan (+ 14 Plugins:
Ammo, Bag, Clock, Coords, GoldTracker, ItemBonuses, LootType, Performance,
Regen, Repair, Rider, StanceSets, XP, WeaponQuickSwap), WIM (+ WIM_Options)

---
*Erstellt im Rahmen der statischen Kompatibilitätsprüfung für CMaNGOS TBC 2.4.3.*
