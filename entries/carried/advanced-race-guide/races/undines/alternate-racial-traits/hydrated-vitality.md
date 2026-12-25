+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/hydrated-vitality"
kind = "racial_trait"
title = "Hydrated Vitality"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Hydrated Vitality", path = "advanced_race_guide/racial_trait/undine/hydrated_vitality.json" },
]
relations = [
  { kind = "part", target = "ref/race/undine", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "175"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/undine", replaces = ["water-affinity"] },
]
+++

An undine with this racial trait gains [fast healing](ref/umr/fast-healing) 2 for 1 round anytime
she submerges completely within a body of natural salt water, fresh water, or brackish water.
Stagnant, poisoned, or trapped water (such as an artificial pit or a _bag of holding_) does not
activate this ability. The undine can heal up to 2 hit points per level per day with this ability,
after which it ceases to function. This racial trait replaces water affinity.
