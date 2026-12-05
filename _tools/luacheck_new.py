# -*- coding: utf-8 -*-
"""AST-Syntax-Check nur fuer die neu hinzugefuegten Addons."""
import os, sys
from luaparser import ast

NEW = """!BugGrabber !Swatter ACP AckisRecipeList AdvancedTradeSkillWindow Aloft Atlas
AtlasLoot AtlasLoot_BCInstances AtlasLoot_Crafting AtlasLoot_OldInstances
AtlasLoot_RepFactions AtlasLoot_SetsandPvP AtlasLoot_WorldLoot AtlasQuest
Atlas_Battlegrounds Atlas_DungeonLocs Atlas_FlightPaths Atlas_OutdoorRaids
AuldLangSyne Bagnon Bagnon_Forever Bagnon_Options Bagnon_Tooltips BankStack
BigWigs Bongos Bongos_AB Bongos_CastBar Bongos_Options Bongos_Roll Bongos_Stats
Bongos_XP CallOfElements Capping Chinchilla Clique DBM_API DBM_Battlegrounds
DBM_BlackTemple DBM_GUI DBM_Hyjal DBM_Karazhan DBM_Outlands DBM_Serpentshrine
DBM_Sunwell DBM_TheEye DBM_ZulAman DPSMate DailiesQuestTracker Decursive DrDamage
EQCompare ElkBuffBars FishingBuddy FocusFrame GFW_FeedOMatic GFW_HuntersHelper
GFW_HuntersHelperUI Gatherer GathererDB_Wowhead Gatherer_HUD GearScoreLite Gladdy
Grid HealBot ItemRack ItemRackOptions KLHThreatMeter LightHeaded
LightHeaded_A20_Data LightHeaded_A40_Data LightHeaded_A60_Data LightHeaded_A80_Data
LightHeaded_H20_Data LightHeaded_H40_Data LightHeaded_H60_Data LightHeaded_H80_Data
LightHeaded_NPC_Data LightHeaded_Quest_Data LightHeaded_deDE_Data MSBTOptions
MikScrollingBattleText MobInfo2 MoveAnything Omen OmniCC OmniCC_Config
OmniCC_Options Outfitter PallyPower Prat Quartz QuestReward SellJunk VendorValues
XLoot XPerl XPerl_ArcaneBar XPerl_CustomHighlight XPerl_Options XPerl_Party
XPerl_PartyPet XPerl_Player XPerl_PlayerBuffs XPerl_PlayerPet XPerl_RaidAdmin
XPerl_RaidFrames XPerl_RaidHelper XPerl_RaidPets XPerl_Target XPerl_TargetTarget
XPerl_Tutorial oGlow pfQuest-tbc sct sct_options sctd sctd_options
zzzModifiedPowerAuras""".split()

# DPSMate-Unteraddons
ROOT = r"D:\01 Kevin\TBC Addons\Interface\AddOns"
NEW += [d for d in os.listdir(ROOT) if d.startswith("DPSMate_")]
MAX = 100 * 1024
errors, checked, skipped = [], 0, 0
for addon in NEW:
    base = os.path.join(ROOT, addon)
    if not os.path.isdir(base): continue
    for dp, _, files in os.walk(base):
        for fn in files:
            if not fn.lower().endswith(".lua"): continue
            p = os.path.join(dp, fn)
            if os.path.getsize(p) > MAX: skipped += 1; continue
            src = open(p, "rb").read()
            if src.startswith(b"\xef\xbb\xbf"): src = src[3:]
            try: text = src.decode("utf-8")
            except UnicodeDecodeError: text = src.decode("latin-1")
            checked += 1
            try: ast.parse(text)
            except Exception as e:
                errors.append((os.path.relpath(p, ROOT), str(e)[:160]))
print(f"Addons: {len(NEW)} | Geprueft: {checked} | >100KB uebersprungen: {skipped}")
print(f"Syntax-Fehler: {len(errors)}")
for r, e in errors: print(f"  {r}: {e}")
sys.exit(1 if errors else 0)
