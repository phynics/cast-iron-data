+++
id = "ref/carried/advanced-race-guide/races/elves/alternate-racial-rules/alternate-racial-traits/spirit-of-the-waters"
kind = "racial_trait"
title = "Spirit of the Waters"
source_ids = ["advanced-race-guide"]
section = ["Races", "Elves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Elves/Alternate Racial Rules/Alternate Racial Traits/Spirit of the Waters", path = "advanced_race_guide/racial_trait/elf/spirit_of_the_waters.json" },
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
  { race = "ref/race/elf", replaces = ["elven-magic", "weapon-familiarity"] },
]
gives = { bonus_languages = ["Aquan", "Celestial", "Draconic", "Gnoll", "Gnome", "Goblin", "Orc", "Sylvan"] }
+++

Some elves have adapted to life in tune with the sea or along the reedy depths of wild rivers and
lakes. They gain a +4 racial bonus on Swim checks, can always take 10 while swimming, and may choose
Aquan as a bonus language. They are proficient with longspear, trident, and net. This racial trait
replaces elven magic and weapon familiarity.
