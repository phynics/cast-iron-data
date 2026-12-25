+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/barrow-warden"
kind = "racial_trait"
title = "Barrow Warden"
source_ids = ["horror-adventures"]
section = ["Races", "Dwarves", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "38"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["defensive-training", "hatred"] },
]
+++

Dwarves with this racial trait gain a +1 bonus on attack rolls and a +1 dodge bonus to their AC
against undead. This racial trait replaces defensive training and hatred.
