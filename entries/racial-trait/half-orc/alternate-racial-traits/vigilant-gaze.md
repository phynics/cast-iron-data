+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/vigilant-gaze"
kind = "racial_trait"
title = "Vigilant Gaze"
source_ids = ["heroes-of-the-high-court"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "heroes-of-the-high-court"
page = "15"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["darkvision"] },
]
gives = { senses = [{ sense = "low-light vision" }] }
+++

Half-orcs trained as bodyguards in foreign courts develop a keen eye for trouble, but their night
vision, unnecessary in well-lit courts, dwindles. Half-orcs with this racial trait gain low-light
vision and have a +1 racial bonus on Perception and Sense Motive checks. This racial trait replaces
darkvision.
