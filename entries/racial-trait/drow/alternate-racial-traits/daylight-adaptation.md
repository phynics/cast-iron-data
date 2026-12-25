+++
id = "ref/racial-trait/drow/alternate-racial-traits/daylight-adaptation"
kind = "racial_trait"
title = "Daylight Adaptation"
source_ids = ["blood-of-shadows"]
section = ["Races", "Drow or Half-Elf", "Alternate Racial Traits"]
tags = ["alternate", "drow"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "14"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["spell-resistance", "light-blindness"] },
]
+++

Some drow with a hint of other racial heritages spend significant time on the surface and maintain
their darkvision, but no longer have the light blindness trait. This racial trait replaces spell
resistance.
