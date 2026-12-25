+++
id = "ref/racial-trait/darkborn/alternate-racial-traits/voice-in-the-darkness"
kind = "racial_trait"
title = "Voice in the Darkness"
source_ids = ["blood-of-shadows"]
section = ["Races", "Darkborn", "Alternate Racial Traits"]
tags = ["alternate", "drow", "dwarf", "elf", "half elf", "half orc"]
relations = [
  { kind = "part", target = "ref/race/drow", label = "alternate" },
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
  { kind = "part", target = "ref/race/elf", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/drow", replaces = ["weapon-familiarity"] },
  { race = "ref/race/dwarf", replaces = ["stonecunning"] },
  { race = "ref/race/elf", replaces = ["weapon-familiarity"] },
  { race = "ref/race/half-elf", replaces = ["adaptability"] },
  { race = "ref/race/half-orc", replaces = ["intimidating"] },
]
+++

**Race Point (RP) cost:** 2 RP

**Prerequisite:** Charisma 13+.

Characters who practice coercion and intimidation in the Darklands or on the Shadow Plane learn to
do so in dim light or no light at all. As long as they are in dim light or darker conditions,
characters with this trait gain a +2 bonus on Intimidate and Stealth checks.

Dwarves can take this trait in place of stonecunning. Drow and elves can take this trait in place of
weapon familiarity. Half-elves can take this trait in place of adaptability. Half-orcs can take this
trait in place of intimidating.
