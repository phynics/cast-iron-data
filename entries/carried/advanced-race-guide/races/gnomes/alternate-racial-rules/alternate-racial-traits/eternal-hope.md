+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/eternal-hope"
kind = "racial_trait"
title = "Eternal Hope"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Eternal Hope", path = "advanced_race_guide/racial_trait/gnome/eternal_hope.json" },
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
  { race = "ref/race/gnome", replaces = ["defensive-training", "hatred"] },
]
+++

Gnomes rarely lose hope and are always confident that even hopeless situations will work out. Gnomes
with this racial trait receive a +2 racial bonus on saving throws against fear and despair effects.
Once per day, after rolling a 1 on a d20, the gnome may reroll and use the second result. This
racial trait replaces defensive training and hatred.
