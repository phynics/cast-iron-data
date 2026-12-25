+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/projection"
kind = "racial_trait"
title = "Projection"
source_ids = ["horror-adventures"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "40"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["orc-ferocity", "weapon-familiarity"] },
]
+++

Some half-orcs channel negative emotions through magic. The DCs of any saving throws against spells
with the fear or pain descriptor they cast increase by 1. This racial trait replaces orc ferocity
and weapon familiarity.
