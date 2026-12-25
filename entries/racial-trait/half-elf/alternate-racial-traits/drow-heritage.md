+++
id = "ref/racial-trait/half-elf/alternate-racial-traits/drow-heritage"
kind = "racial_trait"
title = "Drow Heritage"
source_ids = ["blood-of-shadows"]
section = ["Races", "Drow or Half-Elf", "Alternate Racial Traits"]
tags = ["alternate", "half elf"]
relations = [
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "14"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-elf", changes = ["languages"], gives = { bonus_languages = ["Abyssal", "Aklo", "Aquan", "Common", "Draconic", "Gnome", "Goblin", "Sakvroth"] } },
]
+++

Half-elves with this trait count as drow for the purposes of any effect related to race, including
prerequisites. This racial trait replaces the ability to choose any language as a bonus language,
instead limiting the character to the bonus languages offered to drow.
