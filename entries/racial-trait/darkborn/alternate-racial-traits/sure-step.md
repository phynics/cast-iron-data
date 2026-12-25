+++
id = "ref/racial-trait/darkborn/alternate-racial-traits/sure-step"
kind = "racial_trait"
title = "Sure Step"
source_ids = ["blood-of-shadows"]
section = ["Races", "Darkborn", "Alternate Racial Traits"]
tags = ["alternate", "drow", "half elf"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["keen-senses"] },
  { race = "ref/race/half-elf", replaces = ["keen-senses"] },
]
+++

**Race Point (RP) cost:** 2 RP

Adventurers can spend their whole careers in the alleys and sewers of large cities or the tunnels of
the Darklands. Characters with this trait suffer no movement penalties when blinded or moving in
darkness.

Drow and half-elves can take this trait in place of keen senses.
