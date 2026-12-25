+++
id = "ref/racial-trait/half-elf/alternate-racial-traits/round-ears"
kind = "racial_trait"
title = "Round Ears"
source_ids = ["horror-adventures"]
section = ["Races", "Half-Elves", "Alternate Racial Traits"]
tags = ["alternate", "half elf"]
relations = [
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "39"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-elf", replaces = ["low-light-vision", "adaptability", "keen-senses"] },
]
gives = { traits = ["ref/racial-trait/human/skilled"] }
+++

Sometimes half-elves are born with no obvious elven features. Their parents may even be humans with
only faint traces of elven blood. They gain the human's [skilled](ref/racial-trait/human/skilled)
racial trait. In addition, they receive a +4 racial bonus on Disguise checks to appear human. This
racial trait replaces adaptability, keen senses, and low-light vision.
