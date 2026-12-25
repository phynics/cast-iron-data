+++
id = "ref/racial-trait/wyvaran/alternate-racial-traits/evasive-maneuvers"
kind = "racial_trait"
title = "Evasive Maneuvers"
source_ids = ["inner-sea-races"]
section = ["Races", "Wyvarans", "Alternate Racial Traits"]
tags = ["alternate", "wyvaran"]
relations = [
  { kind = "part", target = "ref/race/wyvaran", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "217"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/wyvaran", replaces = ["slapping-tail", "darkvision"], changes = ["flight"] },
]
gives = { fly_maneuverability = "average" }
+++

Coastal wyvarans often take to the air to defend their territory from intruding ships, and are
forced to learn aerial maneuvers to avoid siege fire. They fly with an average maneuverability
instead of clumsy, and they gain a +2 dodge bonus to AC and on Reflex saving throws against siege
weapons. This racial trait replaces darkvision and slapping tail.
