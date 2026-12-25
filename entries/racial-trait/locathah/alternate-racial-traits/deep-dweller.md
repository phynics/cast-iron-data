+++
id = "ref/racial-trait/locathah/alternate-racial-traits/deep-dweller"
kind = "racial_trait"
title = "Deep Dweller"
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
  { race = "ref/race/locathah", replaces = ["low-light-vision"] },
]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

Locathahs living in deeper waters than coastal shallows have adapted to operating in darkness.
Locathahs who have this racial trait gain darkvision with a range of 60 feet and light sensitivity.
This racial trait replaces low-light vision.
