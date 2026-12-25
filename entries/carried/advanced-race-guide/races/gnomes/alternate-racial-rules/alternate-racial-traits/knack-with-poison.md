+++
id = "ref/carried/advanced-race-guide/races/gnomes/alternate-racial-rules/alternate-racial-traits/knack-with-poison"
kind = "racial_trait"
title = "Knack with Poison"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gnomes", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "gnome"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gnomes/Alternate Racial Rules/Alternate Racial Traits/Knack with Poison", path = "advanced_race_guide/racial_trait/gnome/knack_with_poison.json" },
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
  { race = "ref/race/gnome", replaces = ["illusion-resistance", "obsessive"] },
]
+++

Some gnomes have an instinctive understanding of poisons and their uses. Gnomes gain a +2 racial
bonus on Fortitude saves against poison and a +2 bonus on Craft (alchemy) checks to make poison. The
bonus on Fortitude saving throws against poisons increases to +4 if the gnome accidentally poisons
himself when applying or readying the substance. This racial trait replaces illusion resistance and
obsessive.
