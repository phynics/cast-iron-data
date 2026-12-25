+++
id = "ref/racial-trait/human/alternate-racial-traits/heart-of-the-fey"
kind = "racial_trait"
title = "Heart of the Fey"
source_ids = ["legacy-of-the-first-world"]
section = ["Races", "Humans", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["skilled"] },
]
gives = { senses = [{ sense = "low-light vision" }] }
+++

Fey-touched humans enjoy senses and reactions superior to those of their kin. These humans receive
low-light vision, gain a +1 racial bonus on Reflex and Will saves, and treat Knowledge (nature) and
Perception as class skills. This racial trait replaces skilled.
