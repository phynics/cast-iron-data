+++
id = "ref/carried/advanced-race-guide/races/half-elves/alternate-racial-rules/alternate-racial-traits/drow-blooded"
kind = "racial_trait"
title = "Drow-Blooded"
source_ids = ["advanced-race-guide"]
section = ["Races", "Half-Elves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "half elf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Half-Elves/Alternate Racial Rules/Alternate Racial Traits/Drow-Blooded", path = "advanced_race_guide/racial_trait/half_elf/drow-blooded.json" },
]
relations = [
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "42"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-elf", replaces = ["low-light-vision"] },
]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

Some half-elves born of drow parents exhibit more drow traits than others—particularly many of the
physical features of the drow—and have [darkvision](ref/rule/darkvision) 60 feet and light
blindness. This racial trait replaces the [low-light vision](ref/rule/low-light-vision) racial
trait.
