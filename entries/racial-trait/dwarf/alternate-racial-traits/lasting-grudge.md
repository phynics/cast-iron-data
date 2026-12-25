+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/lasting-grudge"
kind = "racial_trait"
title = "Lasting Grudge"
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

Dwarves are notorious for their long-lasting grudges. Those who live up to this racial reputation
gain a +1 racial bonus on attack rolls against any individual creature that has attacked them 1 day
ago or longer. This racial trait replaces defensive training and hatred.
