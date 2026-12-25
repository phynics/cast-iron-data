+++
id = "ref/racial-trait/elf/alternate-racial-traits/tongue-of-the-sea"
kind = "racial_trait"
title = "Tongue of the Sea"
source_ids = ["pathfinder-124-city-in-the-deep"]
section = ["Races", "Elves", "Mordant Spire Elves", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "pathfinder-124-city-in-the-deep"
page = "80"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["languages"] },
]
gives = { languages = ["Azlanti", "Elven"], bonus_languages = ["Aboleth", "Abyssal", "Aklo", "Aquan", "Common", "Undercommon"] }
+++

Mordant Spire elves speak the ancient languages of their ancestors, enemies, and other creatures
native to the Steaming Sea. Elves with this racial trait begin play speaking Azlanti and Elven.
Elves with high Intelligence scores can choose from the following languages: Aboleth, Abyssal, Aklo,
Aquan, Common, and Undercommon. This racial trait replaces an elf's normal languages.
