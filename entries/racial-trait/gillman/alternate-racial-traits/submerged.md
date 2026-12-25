+++
id = "ref/racial-trait/gillman/alternate-racial-traits/submerged"
kind = "racial_trait"
title = "Submerged"
source_ids = ["blood-of-the-sea"]
section = ["Races", "Gillmen", "Alternate Racial Traits"]
tags = ["alternate", "gillman"]
relations = [
  { kind = "part", target = "ref/race/gillman", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-sea"
page = "9"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gillman", changes = ["water-dependent"] },
]
gives = { senses = [{ sense = "low-light vision" }] }
+++

Gillmen who live in deep water are accustomed to the gloom of the depths. Though these gillmen can
venture onto land, they are uncomfortable doing so and must return to the ocean sooner than other
gillmen. Gillmen with this racial trait gain low-light vision but must submerge themselves in water
every 12 hours or die within 2d4 hours. This modifies their water dependent racial trait.
