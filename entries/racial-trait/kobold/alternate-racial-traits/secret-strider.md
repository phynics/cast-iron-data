+++
id = "ref/racial-trait/kobold/alternate-racial-traits/secret-strider"
kind = "racial_trait"
title = "Secret Strider"
source_ids = ["kobolds-of-golarion"]
section = ["Races", "Kobolds", "Alternate Racial Traits"]
tags = ["alternate", "kobold"]
relations = [
  { kind = "part", target = "ref/race/kobold", label = "alternate" },
]
[[sources]]
publication = "kobolds-of-golarion"
page = "7"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kobold", replaces = ["crafty"] },
]
+++

You have the ability to traverse the wilderness without a trace. Twice per day, you can move through
natural surroundings without leaving a trail for 1 minute, increasing the DC of any attempts to
track you by 10. This racial trait replaces crafty.
