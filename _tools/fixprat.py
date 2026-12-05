# -*- coding: utf-8 -*-
"""Fuegt fehlende deDE-Keys in den deDE-Block von Prat-Modulen ein
(vor dem schliessenden '} end )' des deDE-Blocks)."""
import re

ROOT = r"D:\01 Kevin\TBC Addons\Interface\AddOns\Prat\Prat_Modules"

ADD = {
    r"extras\Presets.lua": '''	["Fin_desc"] = "Aktiviert die Module, die Fin benutzt",
	["Fin_name"] = "Fins Vorlage",
	["Maziel_desc"] = "Nur das Nötigste",
	["Maziel_name"] = "Maziels supersimples Konfiguration",
	["YourCharName_desc"] = "Vorlage von YourCharName",
	["YourCharName_name"] = "YourCharNames Vorlage",
''',
    r"modules\ChannelNames.lua": '''	["chanlink_desc"] = "Macht den Kanal zu einem klickbaren Link, der den Chat für diesen Kanal öffnet.",
	["chanlink_name"] = "Kanal-Link erstellen",
''',
    r"modules\ChatFrames.lua": '''	["framealpha_desc"] = "Setzt den 'eingeblendeten' Alpha-Wert für alle Chatfenster. Hat das aktuelle Chatfenster einen niedrigeren Wert, wird es beim Überfahren mit der Maus 'eingeblendet'",
	["framealpha_name"] = "Alpha-Schwelle",
''',
    r"modules\PlayerNames.lua": '''	["linkifycommon_desc"] = "Häufige Nachrichten verlinken",
	["linkifycommon_name"] = "Häufige Nachrichten verlinken",
''',
    r"modules\Scroll.lua": '''	["Bottom"] = "Von unten nach oben",
	["Top"] = "Von oben nach unten",
''',
}

for rel, block in ADD.items():
    p = ROOT + "\\" + rel
    txt = open(p, encoding="utf-8").read()
    i = txt.find('RegisterTranslations("deDE"')
    if i == -1:
        i = txt.find('NewLocale("deDE"')
    m = re.search(r"\}\s*end\s*\)", txt[i:])
    j = i + m.start() if m else -1
    if i == -1 or j == -1:
        print(f"KEIN deDE-Block: {rel}")
        continue
    txt = txt[:j] + block + txt[j:]
    open(p, "wb").write(txt.encode("utf-8"))
    print(f"{rel}: +{block.count(']=')} Keys")
