+++
id = "ref/carried/advanced-race-guide/races/elves/alternate-racial-rules/alternate-racial-traits/darkvision"
kind = "racial_trait"
title = "Darkvision"
source_ids = ["advanced-race-guide"]
section = ["Races", "Elves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Elves/Alternate Racial Rules/Alternate Racial Traits/Darkvision", path = "advanced_race_guide/racial_trait/elf/darkvision.json" },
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
  { race = "ref/race/elf", replaces = ["low-light-vision"] },
]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

Though uncommon, some groups of elves are born with darkvision, rather than
[low-light vision](ref/rule/low-light-vision). In many cases this is taken as a sign of a drow in
the elf's ancestry, and can lead to persecution within the elf's home community. Elves with this
racial trait gain darkvision with a range of 60 feet, but also gain sensitivity to light and are
dazzled in areas of bright light or within the radius of a _[daylight](ref/spell/daylight)_ spell.
This racial trait replaces low-light vision.
