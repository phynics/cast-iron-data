+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/saltbeard"
kind = "racial_trait"
title = "Saltbeard"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Saltbeard", path = "advanced_race_guide/racial_trait/dwarf/saltbeard.json" },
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
  { race = "ref/race/dwarf", replaces = ["defensive-training", "hatred", "stonecunning"], changes = ["greed"] },
]
+++

Dwarves occasionally found iron cities along rugged seacoasts, and natives of such cities gain a +2
bonus on Profession (sailor) and Survival checks while at sea. They gain a +1 racial bonus on attack
rolls and a +2 dodge bonus to AC against creatures with the aquatic or water subtype. Their greed
racial trait applies only to treasure found in or under the water, but applies to all such treasure
regardless of whether or not it contains metal or gemstones. This racial trait replaces defensive
training, hatred, and stonecunning.
