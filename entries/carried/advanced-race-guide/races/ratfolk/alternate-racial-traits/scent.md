+++
id = "ref/carried/advanced-race-guide/races/ratfolk/alternate-racial-traits/scent"
kind = "racial_trait"
title = "Scent"
source_ids = ["advanced-race-guide"]
section = ["Races", "Ratfolk", "Alternate Racial Traits"]
tags = ["alternate", "ratfolk"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Ratfolk/Alternate Racial Traits/Scent", path = "advanced_race_guide/racial_trait/ratfolk/scent.json" },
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
  { race = "ref/race/ratfolk", replaces = ["tinker"] },
]
gives = { senses = [{ sense = "scent" }] }
+++

Some ratfolk have much more strongly developed senses of smell, instead of keen eyes and ears. These
ratfolk have the scent ability, but take a –2 penalty on all Perception checks based primarily on
sight or hearing. This racial trait replaces tinker.
