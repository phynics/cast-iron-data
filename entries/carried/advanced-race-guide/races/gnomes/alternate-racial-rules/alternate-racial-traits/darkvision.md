+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/darkvision"
kind = "racial_trait"
title = "Darkvision"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Darkvision", path = "advanced_race_guide/racial_trait/gnome/darkvision.json" },
]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "32"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gnome", replaces = ["low-light-vision", "keen-senses"] },
]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

Some gnome strains have lived in the underground depths for so long they have given up on light
entirely and gained darkvision with a range of 60 feet. This racial trait replaces
[low-light vision](ref/rule/low-light-vision) and keen senses.
