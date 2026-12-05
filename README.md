# tbc_addons — WoW 2.4.3 Addon Collection (CMaNGOS-TBC compatible)

Curated collection of the most popular original TBC-era addons, validated for a
**CMaNGOS-TBC** server with a **2.4.3 (Build 8606) client** — Interface `20400`,
Lua 5.1, deDE locale.

## Quick start

1. Copy the folders you want from `Interface/AddOns/` into your client's
   `Interface\AddOns\` directory.
2. Enable them on the character screen ("Addons" button) — check
   "Load out of date AddOns" is **not** needed, all TOCs are pinned to `20400`.
3. Logs/errors are captured by `!BugGrabber` / `!Swatter` if enabled.

The source archives the collection was built from live next to this README
(`*.zip`, `*.rar`) — identical to the extracted folders, kept for provenance.

## Layout

```
Interface/AddOns/   ~207 addon folders, ready to install
_docs/              compatibility reports (German)
_tools/             validation & localization pipeline scripts
*.zip / *.rar       original source archives
```

## Compatibility status

Addons are **client-side only** — they never talk to the core directly, and
CMaNGOS has no server-side addon framework. "CMaNGOS compatible" therefore
means:

- genuine 2.4.3-era releases (not "TBC Classic" 2.5.x builds),
- `## Interface: 20400`, no UTF-8 BOMs in TOCs,
- no unguarded post-2.4.3 APIs (AST/XML validation passed, see `_docs/`),
- deDE locales filled where missing.

Everything in the collection passes these checks. What static validation
**cannot** guarantee is correctness of server-coupled behavior — see
`_docs/KOMPATIBILITAETSBERICHT-ERWEITERUNG.md` §6:

- **DBM / BigWigs** — timers fire on combat-log events produced by the server's
  ScriptDev2 boss scripts; verify Karazhan first.
- **Omen / KLHThreatMeter** — show retail-theory threat; may diverge from
  patched server-side aggro.
- **GroupCalendar** — needs ≥2 players online for its chat-channel sync.
- **Questie** — vanilla-era quest DB, Outland coverage may be spotty;
  pfQuest-tbc is included as alternative.
- **Auc-Advanced** AH scan speed and **GearScoreLite** inspect replies depend
  on server packet timing.

DBM and BigWigs use incompatible sync protocols (`LVBM`/`DBM3*` vs
`BigWigs`/`BWVR`) — in mixed groups every player still gets locally-derived
timers; only pull-timer syncs and version checks don't cross over.

## Inventory highlights

Boss mods (DBM 11 modules, BigWigs) · threat (Omen, KTM) · meters (Recount,
DPSMate) · unit/raid frames (XPerl, Grid, HealBot, Clique, Decursive) ·
questing (QuestHelper, pfQuest, Questie, LightHeaded) · bags (Bagnon) ·
panels (Titan + 13 plugins, FuBar + 8 plugins) · chat (Prat, WIM) ·
economy (Auc-Advanced, Postal) · gear (ItemRack, Outfitter, RatingBuster,
DrDamage, GearScoreLite) · maps (Cartographer3, Atlas/AtlasLoot/AtlasQuest,
Gatherer) · combat text (SCT, MSBT) · buffs/auras (ElkBuffBars,
ModifiedPowerAuras, PallyPower, CallOfElements) · arenas (Gladdy, Capping) ·
error handling (BugGrabber, Swatter, ACP) · misc (OmniCC, Quartz, XLoot,
MoveAnything, Chinchilla, FishingBuddy, GroupCalendar, ...).

## Reports & tools

- `_docs/KOMPATIBILITAETSBERICHT.md` — original batch report
- `_docs/KOMPATIBILITAETSBERICHT-ERWEITERUNG.md` — ~50-addon expansion report
- `_tools/xmlcheck.py`, `luacheck_new.py`, `luacheck_syntax.py`,
  `structcheck.py` — validators
- `_tools/fixlocale.py`, `fixhealbot.py`, `fixprat.py`, `locdiff.py`,
  `blockdiff.py` — deDE locale pipeline (Python + `luaparser` required)

## Sources

Addons were pulled from era-accurate archives:
[legacy-wow.com](https://legacy-wow.com/tbc-addons/),
[addons.rising-gods.de](https://addons.rising-gods.de/), and GitHub mirrors
(`shagu/pfQuest`, `Geigerkind/*`, `Schaka/gladdy`, `laytya/QuestieDev@QuestieTBC`,
`laytya/CallOfElements`, `Minnona/AtlasLoot-Enhanced`, `Shadowed/DRData-1.0`).
