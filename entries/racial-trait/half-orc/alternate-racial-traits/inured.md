+++
id = "ref/racial-trait/half-orc/alternate-racial-traits/inured"
kind = "racial_trait"
title = "Inured"
source_ids = ["horror-adventures"]
section = ["Races", "Half-Orcs", "Alternate Racial Traits"]
tags = ["alternate", "half orc"]
relations = [
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "40"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-orc", replaces = ["orc-ferocity"] },
]
+++

Half-orcs raised by orcs often become desensitized to the violence around them. Half-orcs with this
trait gain a +4 bonus on Will saving throws to avoid [sanity](ref/rule/sanity) damage caused by
encountering monsters, extreme violence, or death. This racial trait replaces orc ferocity.
