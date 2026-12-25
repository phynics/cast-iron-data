+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/bond-to-the-land"
kind = "racial_trait"
title = "Bond to the Land"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Bond to the Land", path = "advanced_race_guide/racial_trait/gnome/bond_to_the_land.json" },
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

Some gnomes have strong ties to specific kinds of terrain, as a holdover from their fey origins.
These gnomes gain a +2 dodge bonus to AC when in a specific terrain type selected from the ranger
list of favored terrains. This choice is made at character creation, and cannot be changed. This
racial trait replaces defensive training and hatred.
