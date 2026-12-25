+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/magic-resistant"
kind = "racial_trait"
title = "Magic Resistant"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Magic Resistant", path = "advanced_race_guide/racial_trait/dwarf/magic_resistant.json" },
]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["hardy"] },
]
+++

Some of the older dwarven clans are particularly resistant to magic. Dwarves with this racial trait
gain [spell resistance](ref/rule/spell-resistance) equal to 5 + their character level. This
resistance can be lowered for 1 round as a standard action. Dwarves with this racial trait take a –2
penalty on all concentration checks made in relation to arcane spells. This racial trait replaces
hardy.
