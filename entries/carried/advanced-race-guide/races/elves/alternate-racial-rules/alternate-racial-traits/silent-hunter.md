+++
id = "ref/carried/advanced-race-guide/races/elves/alternate-racial-rules/alternate-racial-traits/silent-hunter"
kind = "racial_trait"
title = "Silent Hunter"
source_ids = ["advanced-race-guide"]
section = ["Races", "Elves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Elves/Alternate Racial Rules/Alternate Racial Traits/Silent Hunter", path = "advanced_race_guide/racial_trait/elf/silent_hunter.json" },
]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "22"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-magic"] },
]
+++

Elves are renowned for their subtlety and skill. Elves with this racial trait reduce the penalty for
using Stealth while moving by 5 and can make Stealth checks while running at a –20 penalty (this
number includes the penalty reduction from this racial trait). This racial trait replaces elven
magic.
