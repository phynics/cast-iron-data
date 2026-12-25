+++
id = "ref/carried/advanced-race-guide/races/humans/alternate-racial-rules/alternate-racial-traits/heroic"
kind = "racial_trait"
title = "Heroic"
source_ids = ["advanced-race-guide"]
section = ["Races", "Humans", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "human"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Humans/Alternate Racial Rules/Alternate Racial Traits/Heroic", path = "advanced_race_guide/racial_trait/human/heroic.json" },
]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "72"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["bonus-feat"] },
]
+++

Some humans are born heroes. In campaigns that use the optional hero point system, each time these
humans gain a level, they gain 2 hero points instead of 1. If they take the Blood of Heroes feat,
they gain 3 hero points each level instead of 2. This racial trait replaces the bonus feat trait.
