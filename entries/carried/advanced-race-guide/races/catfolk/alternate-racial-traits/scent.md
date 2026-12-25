+++
id = "ref/carried/advanced-race-guide/races/catfolk/alternate-racial-traits/scent"
kind = "racial_trait"
title = "Scent"
source_ids = ["advanced-race-guide"]
section = ["Races", "Catfolk", "Alternate Racial Traits"]
tags = ["alternate", "catfolk"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Catfolk/Alternate Racial Traits/Scent", path = "advanced_race_guide/racial_trait/catfolk/scent.json" },
]
relations = [
  { kind = "part", target = "ref/race/catfolk", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "91"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/catfolk", replaces = ["low-light-vision"] },
]
gives = { senses = [{ sense = "scent" }] }
+++

Some catfolk favor a keen sense of smell over sensitive sight. Catfolk with this racial trait gain
the scent ability. This racial trait replaces the [low-light vision](ref/rule/low-light-vision)
racial trait.
