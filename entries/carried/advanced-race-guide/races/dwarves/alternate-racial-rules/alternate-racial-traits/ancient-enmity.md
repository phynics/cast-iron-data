+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/ancient-enmity"
kind = "racial_trait"
title = "Ancient Enmity"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Ancient Enmity", path = "advanced_race_guide/racial_trait/dwarf/ancient_enmity.json" },
]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "11"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["hatred"] },
]
+++

Dwarves have long been in conflict with elves, especially the hated drow. Dwarves with this racial
trait receive a +1 racial bonus on attack rolls against humanoid creatures of the elf subtype. This
racial trait replaces hatred.
