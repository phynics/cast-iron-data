+++
id = "ref/carried/advanced-race-guide/races/sylphs/alternate-racial-traits/like-the-wind"
kind = "racial_trait"
title = "Like the Wind"
source_ids = ["advanced-race-guide"]
section = ["Races", "Sylphs", "Alternate Racial Traits"]
tags = ["alternate", "sylph"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Sylphs/Alternate Racial Traits/Like the Wind", path = "advanced_race_guide/racial_trait/sylph/like_the_wind.json" },
]
relations = [
  { kind = "part", target = "ref/race/sylph", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "156"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/sylph", replaces = ["energy-resistance"] },
]
gives = { speeds = { land = 35 } }
+++

A sylph with this racial trait gains a +5 foot bonus to her base speed. This racial trait replaces
energy resistance.
