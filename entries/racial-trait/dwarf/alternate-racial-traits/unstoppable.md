+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/unstoppable"
kind = "racial_trait"
title = "Unstoppable"
source_ids = ["inner-sea-races"]
section = ["Races", "Dwarves", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "210"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["hardy"] },
]
+++

Some dwarves train from a young age to outlast orcs on the battlefield. They gain
[Toughness](ref/feat/toughness) as a bonus feat and a +1 racial bonus on Fortitude saves. This
racial trait replaces hardy.
