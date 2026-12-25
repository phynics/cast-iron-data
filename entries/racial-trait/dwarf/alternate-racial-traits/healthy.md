+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/healthy"
kind = "racial_trait"
title = "Healthy"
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
  { race = "ref/race/dwarf", replaces = ["hardy"] },
]
+++

Dwarves with this racial trait gain a +2 racial bonus on saves against disease and poison, and they
need one fewer consecutive successful save (minimum 1) to be cured of diseases and poisons. This
racial trait replaces hardy.
