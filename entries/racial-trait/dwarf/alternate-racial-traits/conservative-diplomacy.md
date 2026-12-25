+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/conservative-diplomacy"
kind = "racial_trait"
title = "Conservative Diplomacy"
source_ids = ["heroes-of-the-high-court"]
section = ["Races", "Dwarves", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "heroes-of-the-high-court"
page = "14"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["stonecunning"] },
]
+++

A dwarf can embrace predictable traditions to avoid social missteps. A dwarf with this racial trait
can rely upon conservative tactics when attempting a Diplomacy check; this choice must be made
before the Diplomacy check is attempted. The dwarf treats any roll of less than 5 on such a
Diplomacy check as though she had rolled a 5, but she treats any roll higher than 15 on such a check
as though she rolled a 15. This racial trait replaces stonecunning.
