+++
id = "ref/racial-trait/halfling/alternate-racial-traits/acquisitive"
kind = "racial_trait"
title = "Acquisitive"
source_ids = ["horror-adventures"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "40"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["keen-senses"] },
]
+++

Halflings with this trait receive a +2 racial bonus on Appraise checks. This bonus increases to +4
when used to determine the most valuable item visible in a treasure hoard. This racial trait
replaces keen senses.
