+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/fey-resilience"
kind = "racial_trait"
title = "Fey Resilience"
source_ids = ["wilderness-origins"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "wilderness-origins"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", replaces = ["spell-like-abilities"] },
]
+++

Even gathlains who leave the First World can retain a bit of the supernatural resilience shared by
many fey. A gathlain with this racial trait gains DR 1/cold iron. This DR increases by 1 for every 5
HD the gathlain has.

This replaces the spell-like abilities racial trait.
