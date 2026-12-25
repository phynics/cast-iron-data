+++
id = "ref/carried/advanced-race-guide/races/goblins/alternate-racial-traits/city-scavenger"
kind = "racial_trait"
title = "City Scavenger"
source_ids = ["advanced-race-guide"]
section = ["Races", "Goblins", "Alternate Racial Traits"]
tags = ["alternate", "goblin"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Goblins/Alternate Racial Traits/City Scavenger", path = "advanced_race_guide/racial_trait/goblin/city_scavenger.json" },
]
relations = [
  { kind = "part", target = "ref/race/goblin", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "114"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/goblin", replaces = ["skilled"] },
]
+++

Goblins who live within the boundaries of human cities survive by scavenging for refuse and hunting
stray animals. Goblins with this trait gain a +2 racial bonus on Perception and Survival checks, and
can use Survival to forage for food while in a city. This racial trait replaces skilled.
