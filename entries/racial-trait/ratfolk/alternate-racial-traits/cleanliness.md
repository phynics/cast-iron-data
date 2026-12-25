+++
id = "ref/racial-trait/ratfolk/alternate-racial-traits/cleanliness"
kind = "racial_trait"
title = "Cleanliness"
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
  { race = "ref/race/ratfolk", replaces = ["rodent-empathy"] },
]
+++

Ratfolk strive to keep themselves and each other immaculately clean, to make it difficult for
disease to spread. A ratfolk with this racial trait gains a +2 bonus on saving throws against
disease, and whenever she exceeds the save DC to recover from a disease effect by 5 or more, she is
treated as though she had succeeded at two consecutive saving throws. This racial trait replaces
rodent empathy.
