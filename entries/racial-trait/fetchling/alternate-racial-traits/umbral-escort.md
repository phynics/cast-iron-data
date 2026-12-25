+++
id = "ref/racial-trait/fetchling/alternate-racial-traits/umbral-escort"
kind = "racial_trait"
title = "Umbral Escort"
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
  { race = "ref/race/fetchling", replaces = ["low-light-vision"], changes = ["spell-like-abilities"] },
]
+++

Some fetchlings descend from talented planar travelers who dwelled in the dark places between worlds
and could conduct others across the planes. A fetchling with this racial trait loses the
_[disguise self](ref/spell/disguise-self)_ spell-like ability, but his
_[shadow walk](ref/spell/shadow-walk)_ and _[plane shift](ref/spell/plane-shift)_ spell-like
abilities need not affect himself only. This racial trait replaces the low-light vision racial trait
and modifies the spell-like abilities racial trait.
