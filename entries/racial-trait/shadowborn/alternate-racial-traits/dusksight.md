+++
id = "ref/racial-trait/shadowborn/alternate-racial-traits/dusksight"
kind = "racial_trait"
title = "Dusksight"
source_ids = ["blood-of-shadows"]
section = ["Races", "Shadowborn", "Alternate Racial Traits"]
tags = ["alternate", "dwarf", "elf", "gnome", "half elf", "half orc", "halfling"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
  { kind = "part", target = "ref/race/elf", label = "alternate" },
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "4"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["darkvision", "hatred"], gives = { senses = [{ sense = "low-light vision" }] } },
  { race = "ref/race/elf", replaces = ["keen-senses"] },
  { race = "ref/race/gnome", replaces = ["keen-senses"] },
  { race = "ref/race/half-elf", replaces = ["keen-senses"] },
  { race = "ref/race/half-orc", replaces = ["weapon-familiarity"], gives = { senses = [{ sense = "low-light vision" }] } },
  { race = "ref/race/halfling", replaces = ["keen-senses"] },
]
+++

**Race Point (RP) cost:** 2 RP

Characters who operate below canopies or fight in dimly lit caves and shadowy planes of existence
learn to use their low-light vision to deduce a foe's position from the flickers of shadows around a
target. When making ranged attacks, characters with this trait can reroll the miss chance granted by
cover to any target in dim light, and take the better of the two rolls. The miss chance for total
concealment applies normally.

Dwarves can take this trait in place of hatred and darkvision, also gaining low-light vision. Elves,
gnomes, half-elves, and halflings can take this trait in place of keen senses. Half-orcs can take
this trait in place of weapon familiarity, also gaining low-light vision.
