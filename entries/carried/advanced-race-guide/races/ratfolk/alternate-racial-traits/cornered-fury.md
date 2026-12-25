+++
id = "ref/carried/advanced-race-guide/races/ratfolk/alternate-racial-traits/cornered-fury"
kind = "racial_trait"
title = "Cornered Fury"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ratfolk", "Alternate Racial Traits"]
tags = ["alternate", "ratfolk"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ratfolk/Alternate Racial Traits/Cornered Fury", path = "advanced_race_guide/racial_trait/ratfolk/cornered_fury.json" },
]
relations = [
  { kind = "part", target = "ref/race/ratfolk", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "150"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ratfolk", replaces = ["swarming"] },
]
+++

Ratfolk can fight viciously when cut off from friends and allies. Whenever a ratfolk with this
racial trait is reduced to half or fewer of his hit points, and has no conscious ally within 30
feet, he gains a +2 racial bonus on melee attack rolls and to Armor Class. This racial trait
replaces swarming.
