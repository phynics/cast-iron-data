+++
id = "ref/carried/advanced-players-guide/rules/races/gnomes/alternate-racial-traits/eternal-hope"
kind = "racial_trait"
title = "Eternal Hope"
source_ids = ["advanced-players-guide"]
section = ["Rules", "Races", "Gnomes", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Players Guide/Rules/Races/Gnomes/Alternate Racial Traits/Eternal Hope", path = "advanced_players_guide/racial_trait/gnome/eternal_hope.json" },
]
relations = [
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
]
[[sources]]
publication = "advanced-players-guide"
page = "14"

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
racial trait replaces the defensive training and hatred racial traits.
