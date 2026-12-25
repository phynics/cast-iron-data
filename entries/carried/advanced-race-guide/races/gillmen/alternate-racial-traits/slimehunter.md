+++
id = "ref/carried/advanced-race-guide/races/gillmen/alternate-racial-traits/slimehunter"
kind = "racial_trait"
title = "Slimehunter"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gillmen", "Alternate Racial Traits"]
tags = ["alternate", "gillman"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gillmen/Alternate Racial Traits/Slimehunter", path = "advanced_race_guide/racial_trait/gillman/slimehunter.json" },
]
relations = [
  { kind = "part", target = "ref/race/gillman", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "188"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gillman", replaces = ["enchantment-resistance"] },
]
+++

Gillmen with this trait are from lineages that have fought against aboleths since the aberrations
rescued their human ancestors. They receive a +2 racial bonus on saving throws against aboleth
spells, [spell-like abilities](ref/umr/spell-like-abilities), and supernatural abilities. This
racial trait replaces enchantment resistance.
