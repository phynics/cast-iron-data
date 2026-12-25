+++
id = "ref/racial-trait/darkborn/alternate-racial-traits/blended-view"
kind = "racial_trait"
title = "Blended View"
source_ids = ["blood-of-shadows"]
section = ["Races", "Darkborn", "Alternate Racial Traits"]
tags = ["alternate", "elf", "gnome", "half elf"]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["keen-senses"] },
  { race = "ref/race/gnome", replaces = ["keen-senses"] },
  { race = "ref/race/half-elf", replaces = ["multitalented"] },
]
requires = [{ sense = "low-light vision" }]
gives = { senses = [{ sense = "darkvision", range = 60 }] }
+++

**Race Point (RP) cost:** 2 RP

**Prerequisite:** low-light vision.

Half-drow whose non-drow parent had low-light vision might be blessed with a legacy of versatile
senses. Characters with this trait keep their low-light vision but also gain darkvision to a
distance of 60 feet.

Elves or gnome can take this trait in place of keen senses. Half-elves can take this trait in place
of multitalented.
