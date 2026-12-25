+++
id = "ref/carried/advanced-race-guide/races/oreads/alternate-racial-traits/stone-in-the-blood"
kind = "racial_trait"
title = "Stone in the Blood"
source_ids = ["advanced-race-guide"]
section = ["Races", "Oreads", "Alternate Racial Traits"]
tags = ["alternate", "oread"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Oreads/Alternate Racial Traits/Stone in the Blood", path = "advanced_race_guide/racial_trait/oread/stone_in_the_blood.json" },
]
relations = [
  { kind = "part", target = "ref/race/oread", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "145"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/oread", replaces = ["earth-affinity"] },
]
+++

Oreads with this racial trait mimic the healing abilities of the mephits, gaining
[fast healing](ref/umr/fast-healing) 2 for 1 round anytime they are subject to acid damage (the acid
damage does not need to overcome the oread's resistances or immunities to activate this ability).
The oread can heal up to 2 hit points per level per day with this ability, after which it ceases to
function. This racial trait replaces earth affinity.
