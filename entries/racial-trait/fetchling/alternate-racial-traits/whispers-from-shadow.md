+++
id = "ref/racial-trait/fetchling/alternate-racial-traits/whispers-from-shadow"
kind = "racial_trait"
title = "Whispers from Shadow"
source_ids = ["blood-of-shadows"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "6"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", replaces = ["skilled"] },
]
+++

Fetchlings from Absalom are known for wheeling and dealing from the city's shadows. A fetchling with
this racial trait gains a +4 racial bonus on Bluff checks when he tells a lie and wants to convince
an opponent that what he is saying is true. This racial trait replaces the skilled racial trait.
