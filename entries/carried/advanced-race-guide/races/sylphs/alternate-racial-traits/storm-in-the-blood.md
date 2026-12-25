+++
id = "ref/carried/advanced-race-guide/races/sylphs/alternate-racial-traits/storm-in-the-blood"
kind = "racial_trait"
title = "Storm in the Blood"
source_ids = ["advanced-race-guide"]
section = ["Races", "Sylphs", "Alternate Racial Traits"]
tags = ["alternate", "sylph"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Sylphs/Alternate Racial Traits/Storm in the Blood", path = "advanced_race_guide/racial_trait/sylph/storm_in_the_blood.json" },
]
relations = [
  { kind = "part", target = "ref/race/sylph", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "157"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/sylph", replaces = ["air-affinity"] },
]
+++

A sylph with this racial trait gains [fast healing](ref/umr/fast-healing) 2 for 1 round anytime she
takes electricity damage (whether or not this electricity damage gets through her electricity
resistance). The sylph can heal up to 2 hit points per level per day with this ability, after which
it ceases to function. This racial trait replaces air affinity.
