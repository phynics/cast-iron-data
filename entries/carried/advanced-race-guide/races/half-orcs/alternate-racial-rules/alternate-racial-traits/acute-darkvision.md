+++
id = "ref/carried/advanced-race-guide/races/half-orcs/alternate-racial-rules/alternate-racial-traits/acute-darkvision"
kind = "racial_trait"
title = "Acute Darkvision"
source_ids = ["advanced-race-guide"]
section = ["Races", "Half-Orcs", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Half-Orcs/Alternate Racial Rules/Alternate Racial Traits/Acute Darkvision", path = "advanced_race_guide/racial_trait/half_orc/acute_darkvision.json" },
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
  { race = "ref/race/half-orc", replaces = ["orc-ferocity"] },
]
gives = { senses = [{ sense = "darkvision", range = 90 }] }
+++

Some half-orcs have exceptionally sharp [darkvision](ref/rule/darkvision), gaining darkvision 90
feet. This racial trait replaces orc ferocity.
