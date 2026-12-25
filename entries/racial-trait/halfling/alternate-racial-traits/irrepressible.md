+++
id = "ref/racial-trait/halfling/alternate-racial-traits/irrepressible"
kind = "racial_trait"
title = "Irrepressible"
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
  { race = "ref/race/halfling", replaces = ["fearless"] },
]
+++

Halflings with this trait receive a +2 racial bonus on saving throws against dominate and possession
effects. This bonus stacks with the bonus granted by halfling luck. This racial trait replaces
fearless.
