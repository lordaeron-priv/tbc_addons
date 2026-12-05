# -*- coding: utf-8 -*-
"""Repariert die deDE-Injections: alles ab Marker bis 'end' wird durch sauberen
UTF-8-Block ersetzt."""
import sys

def rewrite(path, marker, block):
    txt = open(path, "rb").read().decode("utf-8", errors="replace")
    i = txt.find(marker)
    j = txt.rfind("\nend")
    if i == -1 or j == -1 or j < i:
        print(f"MARKER/END fehlt in {path} (i={i}, j={j})"); return
    out = txt[:i] + block + txt[j:]
    open(path, "wb").write(out.encode("utf-8"))
    print(f"{path} repariert")

# ---------- DBM_API ----------
dbm_api = """-- weitere Tabs/Zonen (nachgetragen)
	DBMGUI_TAB_AQ20		= "Ruinen von Ahn'Qiraj";
	DBMGUI_TAB_AQ20_TEXT	= "AQ20";
	DBMGUI_TAB_AQ40		= "Ahn'Qiraj";
	DBMGUI_TAB_AQ40_TEXT	= "AQ40";
	DBMGUI_TAB_BG_TEXT	= "BGs";
	DBMGUI_TAB_BG_TITLE_TEXT	= "Schlachtfelder";
	DBMGUI_TAB_BWL		= "Pechschwingenhort";
	DBMGUI_TAB_BWL_TEXT	= "BWL";
	DBMGUI_TAB_MC		= "Geschmolzener Kern";
	DBMGUI_TAB_MC_TEXT	= "MC";
	DBMGUI_TAB_NAXX		= "Naxxramas";
	DBMGUI_TAB_NAXX_TEXT	= "Naxx";
	DBMGUI_TAB_OTHER	= "Andere";
	DBMGUI_TAB_OTHER_BC	= "Andere (BC)";
	DBMGUI_TAB_OTHER_TEXT	= "Andere";
	DBMGUI_TAB_ZG		= "Zul'Gurub";
	DBMGUI_TAB_ZG_TEXT	= "ZG";
	DBM_AZUREGOS_NAME	= "Azuregos";
	DBM_BAR_STYLE_GLAZE	= "Glaze";
	DBM_BATTLEGROUND	= "Schlachtfeld";
	DBM_BATTLEGROUNDS	= "Schlachtfelder";
	DBM_BLACK_MORASS	= "Der Schwarze Morast";
	DBM_COMBAT_TABLE_WARNING	= "WARNUNG: Ein Boss-Mod mit dieser ID ist bereits registriert, aktualisiere Informationen...";
	DBM_COPY_PASTE_NOW	= "Drücke Strg+C, um die URL in die Zwischenablage zu kopieren";
	DBM_COPY_PASTE_URL	= "URL kopieren & einfügen";
	DBM_CRITS		= "Krits";
	DBM_ERROR_INVALID_MODID	= "FEHLER: Die Mod-ID muss ein String sein!";
	DBM_ERROR_MODID_EXISTS	= "FEHLER: Ein Mod mit der ID '%s' existiert bereits!";
	DBM_GENERIC_ENRAGE_WARN	= "Berserker in %s %s";
	DBM_GENERIC_PHASE_MSG	= "Phase %s";
	DBM_GENERIC_PHASE_MSG2	= "%s. Phase";
	DBM_GUI_COMBATLOG_DEFAULT_RANGE	= "Combatlog auf Standardreichweite gesetzt";
	DBM_GUI_COMBATLOG_LONG_RANGE	= "Combatlog auf große Reichweite gesetzt";
	DBM_GUI_COMBATLOG_MAX_RANGE	= "Combatlog auf maximale Reichweite gesetzt";
	DBM_GUI_COMBATLOG_MIN_RANGE	= "Combatlog auf minimale Reichweite gesetzt";
	DBM_HITS		= "Treffer";
	DBM_LOAD_GUI_ERROR_FORMAT	= "Fehler beim Laden der GUI: %s";
	DBM_LOAD_GUI_ERROR_UNKNOWN	= "Unbekannter Fehler beim Laden der GUI.";
	DBM_MISC		= "Sonstiges";
	DBM_MSG_CLEANICONS	= "Schlachtzug-Symbole aufgeräumt!";
	DBM_NOGUI_ERROR		= "Bitte aktiviere die DBM-GUI, um diese Funktion zu nutzen";
	DBM_NOSYNCBARS		= "Derzeit sind keine Leisten vorhanden";
	DBM_NO_GUI_TAB		= "Keine GUI";
	DBM_OUTDOOR_EMERISS	= "Smariss";
	DBM_OUTDOOR_LETHON	= "Lethon";
	DBM_OUTDOOR_TAERAR	= "Taerar";
	DBM_OUTDOOR_YSONDRE	= "Ysondre";
	DBM_RANGE_FRAME_BANDAGE_MISSING	= "Fehler beim Setzen der Reichweiten-Anzeige auf 15 Meter. Bitte stelle sicher, dass du einen Schweren Netherstoffverband dabei hast.";
	DBM_REQUEST_BARS_FAILED	= "Fehler: Das Timer-Wiederherstellungssystem benötigt mindestens einen Spieler mit Version 2.60 oder höher in deiner Schlachtgruppe.";
	DBM_REQUEST_BARS_FROM	= "Fordere Leisten von %s an...";
	DBM_SHADOWMOON		= "Schattenmondtal";
	DBM_SHOW_MISSED_WHISPER	= "|Hplayer:%1\\$s|h[%1\\$s]|h: %2\\$s";
	DBM_UPGRADE		= "Upgrade";
	DRT_INVITE_NOPERMISSION	= "Du musst Assistent oder Leiter sein, um diese Funktion zu nutzen.";
	DRT_PULLCOMMAND_ANNOUNCE	= "*** Pull kommt ***";
	DRT_PULLCOMMAND_FAILED	= "Bitte benutze /dbm pull 10";
	DRT_PULLCOMMAND_PREWARN	= "*** Pull in %d Sek ***";
	DRT_PULLCOMMAND_SELFWARN	= "JETZT PULLEN";
	DRT_SPAMBLOCK_OPTION_SET	= "Spamblock-Option \\"%s\\" auf \\"%s\\" gesetzt";
"""
rewrite(r"D:\01 Kevin\TBC Addons\Interface\AddOns\DBM_API\localization.de.lua",
        "-- weitere Tabs/Zonen (nachgetragen)", dbm_api)

# ---------- DBM_GUI ----------
dbm_gui = """DBMGUI_ABOUTTITLE	= "Über"
DBMGUI_BARS2_CHECKBOX_STATUSBAR_ENABLE	= "Riesige Statusleisten aktivieren"
DBMGUI_BARS2_SLIDER_ENLARGEAFTER_PERC_TEXT	= "Leisten bei %.0f%% vergrößern"
DBMGUI_BARS2_SLIDER_ENLARGEAFTER_TEXT	= "Leisten %.1f Sekunden vor Ablauf vergrößern"
DBMGUI_BARS2_SLIDER_ENLARGMAXTIME_TEXT	= "Nur vergrößern wenn Restzeit < %.0f Sekunden"
DBMGUI_BARS2_TITLE_STATUSBARS	= "Riesige Statusleisten-Timer"
DBMGUI_BUTTON_LOADADDON	= "AddOn laden"
DBMGUI_BUTTON_RAIDWARNING_RESET_COLOR	= "Farben zurücksetzen"
DBMGUI_BUTTON_STATUSBAR_AUTOCOLORBARS	= "Dynamische Leistenfarbe"
DBMGUI_BUTTON_STATUSBAR_FLASHONEND	= "Leiste bei Timer-Ende blinken lassen"
DBMGUI_CHECKBOX_ALLOWSYNCFROMOLDCLIENT	= "Sync von alten Clients akzeptieren"
DBMGUI_CHECKBOX_ALLOW_STATUS_COMMAND	= "Spielern erlauben, den Kampfstatus abzufragen (Flüster \\"status\\")"
DBMGUI_CHECKBOX_ENABLE_RAIDWARNINGFRAME	= "RaidWarning-Fenster aktivieren"
DBMGUI_CHECKBOX_ENABLE_SELFWARNINGFRAME	= "Lokale Warnungen aktivieren"
DBMGUI_CHECKBOX_HIDEPLAYERNAMESINRAIDS	= "Spielernamen beim Beitritt zu einer Schlachtgruppe verstecken"
DBMGUI_CHECKBOX_SHOWCOMBATINFO	= "Kampfinformationen wie Kampfdauer anzeigen"
DBMGUI_DROPDOWN_BAR_OPTIONS	= "Leisten"
DBMGUI_DROPDOWN_LEVEL_1	= "Burning Crusade"
DBMGUI_DROPDOWN_LEVEL_2	= "WoW Classic"
DBMGUI_RAIDWARNING_EXAMPLE_NEW	= "|cff%.2x%.2x%.2xFarbe 1|r |cff%.2x%.2x%.2xFarbe 2|r |cff%.2x%.2x%.2xFarbe 3|r |cff%.2x%.2x%.2xFarbe 4|r"
DBMGUI_SIDEFRAME_TAB6	= "Über"
DBMGUI_TITLE_COMBATSYSTEM	= "Kampferkennungssystem"
DBMGUI_TITLE_RAIDOPTIONS	= "Schlachtzug-Optionen"
"""
rewrite(r"D:\01 Kevin\TBC Addons\Interface\AddOns\DBM_GUI\localization.gui.de.lua",
        "DBMGUI_ABOUTTITLE", dbm_gui)

# ---------- XPerl_RaidFrames ----------
xperl = """	XPERL_RAID_AFK	= "AFK"
	XPERL_RAID_AUTOPROMOTE	= "Auto-Beförderung"
	XPERL_RAID_DND	= "DND"
	XPERL_RAID_RESSER_AVAIL	= "Wiederbeleber verfügbar: "
	XPERL_RAID_RESSING	= " belebt wieder"
	XPERL_RAID_TOOLTIP_BUFFEXPIRING	= "%ss %s läuft in %s ab"
"""
rewrite(r"D:\01 Kevin\TBC Addons\Interface\AddOns\XPerl_RaidFrames\localization.deDE.lua",
        "\tXPERL_RAID_AFK", xperl)
