+++
id = "ref/racial-trait/kobold/alternate-racial-traits/day-raider"
kind = "racial_trait"
title = "Day Raider"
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
  { race = "ref/race/kobold", replaces = ["darkvision", "light-sensitivity"], gives = { senses = [{ sense = "low-light vision" }] } },
]
+++

You're one of the few kobolds born with a greater tolerance for sunlight. You don't have light
sensitivity, and you have low-light vision instead of darkvision.
