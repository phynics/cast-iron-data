+++
id = "ref/racial-trait/halfling/alternate-racial-traits/driven-worker"
kind = "racial_trait"
title = "Driven Worker"
source_ids = ["inner-sea-races"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "213"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["sure-footed"] },
]
+++

Many halfling families have developed techniques to accomplish work faster and more efficiently,
whether to contribute to the community or to please overbearing masters. These halflings gain a +4
racial bonus on checks with one Craft, Perform, or Profession skill. This racial trait replaces
sure-footed.
