+++
id = "ref/carried/advanced-race-guide/races/half-orcs/alternate-racial-rules/alternate-racial-traits/forest-walker"
kind = "racial_trait"
title = "Forest Walker"
source_ids = ["advanced-race-guide"]
section = ["Races", "Half-Orcs", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Half-Orcs/Alternate Racial Rules/Alternate Racial Traits/Forest Walker", path = "advanced_race_guide/racial_trait/half_orc/forest_walker.json" },
]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "52"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["darkvision"] },
]
gives = { senses = [{ sense = "low-light vision" }] }
+++

More at home in the forests and jungles of the world, these half-orcs are well adapted to their
surroundings. Half-orcs with this trait have [low-light vision](ref/rule/low-light-vision) and gain
a +2 racial bonus on Climb checks. This racial trait replaces [darkvision](ref/rule/darkvision).
