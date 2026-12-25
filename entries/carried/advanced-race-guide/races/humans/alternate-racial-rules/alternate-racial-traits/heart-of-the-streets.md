+++
id = "ref/carried/advanced-race-guide/races/humans/alternate-racial-rules/alternate-racial-traits/heart-of-the-streets"
kind = "racial_trait"
title = "Heart of the Streets"
source_ids = ["advanced-race-guide"]
section = ["Races", "Humans", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "human"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Humans/Alternate Racial Rules/Alternate Racial Traits/Heart of the Streets", path = "advanced_race_guide/racial_trait/human/heart_of_the_streets.json" },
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
  { race = "ref/race/human", replaces = ["skilled"] },
]
+++

Humans from bustling cities are skilled with crowds. They gain a +1 racial bonus on Reflex saves and
a +1 dodge bonus to Armor Class when adjacent to at least two other allies. Crowds do not count as
difficult terrain for them. This racial trait replaces skilled.
