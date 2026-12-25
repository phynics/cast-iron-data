+++
id = "ref/carried/advanced-race-guide/races/tengus/alternate-racial-traits/carrion-sense"
kind = "racial_trait"
title = "Carrion Sense"
source_ids = ["advanced-race-guide"]
section = ["Races", "Tengus", "Alternate Racial Traits"]
tags = ["alternate", "tengu"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Tengus/Alternate Racial Traits/Carrion Sense", path = "advanced_race_guide/racial_trait/tengu/carrion_sense.json" },
]
relations = [
  { kind = "part", target = "ref/race/tengu", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "163"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tengu", replaces = ["gifted-linguist"], note = "Scent only for corpses and badly wounded creatures." },
]
+++

Many tengus have a natural ability to sniff out carrion. While their sense of smell isn't as keen as
that of other species, it is particularly attuned to the scent of injuries or death. Tengus with
this racial trait have a limited scent ability, which only functions for corpses and badly wounded
creatures (50% or fewer hit points). This racial trait replaces gifted linguist.
