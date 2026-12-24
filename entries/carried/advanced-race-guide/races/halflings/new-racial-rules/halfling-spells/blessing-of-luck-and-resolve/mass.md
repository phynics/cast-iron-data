+++
id = "ref/carried/advanced-race-guide/races/halflings/new-racial-rules/halfling-spells/blessing-of-luck-and-resolve/mass"
kind = "spell"
title = "Blessing Of Luck And Resolve, Mass"
aon = "SpellDisplay.aspx?ItemName=Blessing%20of%20Luck%20and%20Resolve%2C%20Mass"
source_ids = ["advanced-race-guide"]
section = ["Races", "Halflings", "New Racial Rules", "Halfling Spells", "Blessing Of Luck And Resolve"]
tags = ["enchantment", "compulsion", "mind-affecting"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Halflings/New Racial Rules/Halfling Spells/Blessing Of Luck And Resolve/Mass", path = "advanced_race_guide/spell/blessing_of_luck_and_resolve_mass.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/blessing-of-luck-and-resolve" },
]

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Cleric", level = 6 },
  { class = "Inquisitor", level = 6 },
  { class = "Oracle", level = 6 },
  { class = "Paladin", level = 4 },
  { class = "Warpriest", level = 6 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one creature/level, no two of which can be more than 30 ft. apart" },
]
duration = "1 minute/level (D), special see below"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
+++

::: statblock
School: enchantment (compulsion) \[mind-affecting\]
Level: 4: Paladin\
6: Cleric, Inquisitor, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Targets: one creature/level, no two of which can be more than 30 ft. apart
Duration: 1 minute/level (D), special see below
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
:::

_Functions like blessing of luck and resolve, except that it affects multiple creatures._

This spell functions like _[blessing of luck and resolve](ref/spell/blessing-of-luck-and-resolve)_,
except that it affects multiple creatures.
