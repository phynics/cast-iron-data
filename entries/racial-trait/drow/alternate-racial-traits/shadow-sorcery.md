+++
id = "ref/racial-trait/drow/alternate-racial-traits/shadow-sorcery"
kind = "racial_trait"
title = "Shadow Sorcery"
source_ids = ["blood-of-shadows"]
section = ["Races", "Drow or Half-Elf", "Alternate Racial Traits"]
tags = ["alternate", "drow"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "15"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["poison-use"] },
]
+++

Drow with this trait have a supernatural affinity for shadow. A drow sorcerer with the shadow
bloodline treats her Charisma score as 2 points higher for all sorcerer class abilities and for
spells with the shadow descriptor she casts. This racial trait replaces poison use.
