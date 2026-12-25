+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/xenophobic"
kind = "racial_trait"
title = "Xenophobic"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Xenophobic", path = "advanced_race_guide/racial_trait/dwarf/xenophobic.json" },
]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["languages"], note = "The dwarf gains no bonus languages from a high Intelligence score." },
]
gives = { languages = ["Dwarven"] }
+++

Isolationist dwarves despise non-dwarven humanoids. They speak only Dwarven and do not gain any
bonus languages from possessing a high Intelligence score. In addition, they learn only one language
per 2 ranks of Linguistics they possess. However, their untrusting nature gives them a +1 bonus
against mind-affecting effects, except for fear affects. This racial trait replaces a dwarf's normal
languages.
