+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/surface-survivalist"
kind = "racial_trait"
title = "Surface Survivalist"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Surface Survivalist", path = "advanced_race_guide/racial_trait/dwarf/surface_survivalist.json" },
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
  { race = "ref/race/dwarf", replaces = ["darkvision"] },
]
+++

Some dwarves have dwelt so long aboveground they have lost their ability to see at night. However,
their adaptation to extreme environments allows them to treat wind conditions (when determining
whether or not they are checked or blown away) and either hot or cold climates (choose one) as one
step less severe. This racial trait replaces [darkvision](ref/rule/darkvision).
