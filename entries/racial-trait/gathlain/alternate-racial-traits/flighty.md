+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/flighty"
kind = "racial_trait"
title = "Flighty"
source_ids = ["ultimate-wilderness"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", replaces = ["natural-armor"] },
]
+++

Some gathlains are too easily distracted to miss anything going on around them. They gain Perception
as a class skill and gain a +2 racial bonus on saving throws against patterns and effects that cause
the fascinated condition.

This replaces natural armor.
