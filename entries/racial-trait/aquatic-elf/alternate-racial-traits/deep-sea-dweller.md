+++
id = "ref/racial-trait/aquatic-elf/alternate-racial-traits/deep-sea-dweller"
kind = "racial_trait"
title = "Deep Sea Dweller"
source_ids = ["blood-of-the-sea"]
section = ["Races", "Aquatic Elves", "Alternate Racial Traits"]
tags = ["alternate", "aquatic elf"]
relations = [
  { kind = "part", target = "ref/race/aquatic-elf", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-sea"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/aquatic-elf", replaces = ["low-light-vision", "elven-immunities"] },
]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

Aquatic elves who live far beneath the surface have adapted to the inhospitable conditions of the
ocean depths. Aquatic elves with this racial trait gain darkvision with a range of 60 feet and cold
resistance 5. This racial trait replaces low-light vision and elven immunities.
