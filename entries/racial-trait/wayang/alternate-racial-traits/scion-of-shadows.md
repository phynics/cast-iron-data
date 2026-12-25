+++
id = "ref/racial-trait/wayang/alternate-racial-traits/scion-of-shadows"
kind = "racial_trait"
title = "Scion of Shadows"
source_ids = ["blood-of-shadows"]
section = ["Races", "Wayangs", "Alternate Racial Traits"]
tags = ["alternate", "wayang"]
relations = [
  { kind = "part", target = "ref/race/wayang", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/wayang", replaces = ["light-and-dark", "shadow-resistance"] },
]
+++

Some wayangs retain an uncommonly powerful connection to the Plane of Shadow. A wayang with this
racial trait counts as an outsider (native) and a humanoid (wayang) for any effect related to race,
including feat prerequisites and spells that affect humanoids. In addition, attacks made against
such a wayang in dim light have a 50% miss chance instead of the normal 20% miss chance. This
ability doesn't grant total concealment; it only increases the miss chance. This racial trait
replaces light and dark and shadow resistance.
