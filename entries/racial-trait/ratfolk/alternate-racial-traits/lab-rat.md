+++
id = "ref/racial-trait/ratfolk/alternate-racial-traits/lab-rat"
kind = "racial_trait"
title = "Lab Rat"
source_ids = ["monster-codex"]
section = ["Races", "Ratfolk", "Alternate Racial Traits"]
tags = ["alternate", "ratfolk"]
relations = [
  { kind = "part", target = "ref/race/ratfolk", label = "alternate" },
]
[[sources]]
publication = "monster-codex"
page = "176"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ratfolk", replaces = ["tinker"] },
]
+++

For every ingenious ratfolk inventor, there is another who must inevitably test the invention. Those
who survive enough experiments sometimes develop strange metabolic quirks that grant them heightened
resilience and, on occasion, fortunate side effects when consuming alchemical or magical draughts.
As a result, they gain a +1 racial bonus on saving throws against poison, alchemical weapons, and
harmful effects from drinking potions or elixirs. In addition, once per day such a ratfolk can
either increase the caster level of a potion he consumes by 1 or double the duration of an
alchemical remedy he consumes or applies to himself (to a maximum of 4 hours). This racial trait
replaces tinker.
