+++
id = "ref/carried/advanced-race-guide/races/elves/alternate-racial-rules/alternate-racial-traits/arcane-focus"
kind = "racial_trait"
title = "Arcane Focus"
source_ids = ["advanced-race-guide"]
section = ["Races", "Elves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Elves/Alternate Racial Rules/Alternate Racial Traits/Arcane Focus", path = "advanced_race_guide/racial_trait/elf/arcane_focus.json" },
]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "22"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["weapon-familiarity"] },
]
+++

Some elven families have such long traditions of producing wizards (and other arcane spellcasters)
that they raise their children with the assumption each is destined to be a powerful magic-user,
with little need for mundane concerns such as skill with weapons. Elves with this racial trait gain
a +2 racial bonus on concentration checks made to cast arcane spells defensively. This racial trait
replaces weapon familiarity.
