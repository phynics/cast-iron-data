+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/slag-child"
kind = "racial_trait"
title = "Slag Child"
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
  { race = "ref/race/dwarf", replaces = ["defensive-training", "hatred"] },
]
+++

Dwarves from dishonored families must append "-slag," "-slagsun," or "-slagdam" to their surnames to
indicate their shameful status. These dwarves are commonly banished or ostracized; they are forced
to eke out a living at the fringes of dwarven settlements or in bleak wilderness areas such as the
Kodar Mountains. They gain a +2 racial bonus on Stealth and Survival checks. This racial trait
replaces defensive training and hatred.
