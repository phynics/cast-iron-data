+++
id = "ref/spell/arodens-magic-army"
kind = "spell"
title = "Aroden's Magic Army"
aon = "SpellDisplay.aspx?ItemName=Aroden%27s%20Magic%20Army"
source_ids = ["arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "arodens_magic_army", path = "json/spells.json" },
]
[[sources]]
publication = "arcane-anthology"
page = "7"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Shaman", level = 8 },
  { class = "Sorcerer", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Targets", value = "weapons carried by allies" },
]
duration = "1 hour/level"
saving_throw = "Will negates (harmless) (object)"
spell_resistance = "yes (harmless) (object)"
summary = { text = "Allies' weapons get +1 per 5 caster levels (max +4). Manufactured weapons only.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 7: Arcanist, Sorcerer, Wizard\
8: Shaman
Casting time: 1 standard action
Components: V, S, DF
Range: long (400 ft. + 40 ft./level)
Duration: 1 hour/level
Saving throw: Will negates (harmless) (object)
Spell resistance: yes (harmless) (object)
Targets: weapons carried by allies
:::

Clerics of [Iomedae](ref/faith/iomedae) and [Milani](ref/faith/milani) can prepare this spell as an 8th-level spell.

You imbue all manufactured weapons carried by allies within range with magic, granting each weapon a
+1 enhancement bonus on attack rolls and damage rolls per 5 caster levels (maximum +4).
