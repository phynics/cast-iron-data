+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/pain-tolerance"
kind = "racial_trait"
title = "Pain Tolerance"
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
  { race = "ref/race/half-orc", replaces = ["intimidating", "orc-ferocity"] },
]
+++

Some half-orcs have an increased tolerance for pain. They gain DR 1/— against nonlethal damage and
receive a +2 racial bonus on saving throws against spells and spell-like effects with the pain
descriptor. This racial talent replaces intimidating and orc ferocity.
