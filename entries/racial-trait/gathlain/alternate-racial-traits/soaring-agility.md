+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/soaring-agility"
kind = "racial_trait"
title = "Soaring Agility"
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
  { race = "ref/race/gathlain", replaces = ["natural-armor"] },
]
+++

A gathlain whose seed spends a long time drifting through the air before coming to rest grows with a
natural aerial agility. Gathlains with this racial trait gain a +1 dodge bonus to AC against attacks
originating from at least 20 feet below the gathlain.

This replaces natural armor.
