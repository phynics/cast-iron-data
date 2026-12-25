+++
id = "ref/carried/advanced-race-guide/races/ifrits/alternate-racial-traits/fire-in-the-blood"
kind = "racial_trait"
title = "Fire in the Blood"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ifrits", "Alternate Racial Traits"]
tags = ["alternate", "ifrit"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ifrits/Alternate Racial Traits/Fire in the Blood", path = "advanced_race_guide/racial_trait/ifrit/fire_in_the_blood.json" },
]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "126"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", replaces = ["fire-affinity"] },
]
+++

Ifrits with this racial trait mimic the healing abilities of the mephits, gaining
[fast healing](ref/umr/fast-healing) 2 for 1 round anytime they take fire damage (whether or not
this fire damage gets through their fire resistance). The ifrits can heal up to 2 hit points per
level per day with this ability, after which it ceases to function. This racial trait replaces fire
affinity.
