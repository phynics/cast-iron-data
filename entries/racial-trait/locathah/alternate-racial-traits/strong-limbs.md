+++
id = "ref/racial-trait/locathah/alternate-racial-traits/strong-limbs"
kind = "racial_trait"
title = "Strong Limbs"
source_ids = ["blood-of-the-sea"]
section = ["Races", "Locathahs", "Alternate Racial Traits"]
tags = ["alternate", "locathah"]
relations = [
  { kind = "part", target = "ref/race/locathah", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-sea"
page = "11"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/locathah", changes = ["slow-speed", "fast-swimmer"], gives = { speeds = { land = 20, swim = 40 } } },
]
+++

Some locathahs have powerful legs that are very useful on land but limit their mobility underwater.
These locathahs have a base land speed of 20 feet and a swim speed of 40 feet. This racial trait
modifies fast swimmer and slow speed.
