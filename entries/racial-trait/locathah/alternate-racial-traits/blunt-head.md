+++
id = "ref/racial-trait/locathah/alternate-racial-traits/blunt-head"
kind = "racial_trait"
title = "Blunt Head"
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
  { race = "ref/race/locathah", changes = ["fast-swimmer"], gives = { speeds = { swim = 40 } } },
]
+++

Some locathahs develop blunt, flat heads with sharp, needlelike teeth and well-muscled jaws. This
head shape reduces their swim speed to 40 feet but provides the locathah with a bite attack. This is
a primary natural attack that deals 1d4 points of piercing damage. This racial trait modifies fast
swimmer.
