+++
id = "ref/racial-trait/shadowborn/alternate-racial-traits/dimdweller"
kind = "racial_trait"
title = "Dimdweller"
source_ids = ["blood-of-shadows"]
section = ["Races", "Shadowborn", "Alternate Racial Traits"]
tags = ["alternate", "dwarf", "elf", "gnome", "half elf", "half orc", "halfling", "human"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
  { kind = "part", target = "ref/race/elf", label = "alternate" },
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "4"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["greed", "stonecunning"] },
  { race = "ref/race/elf", replaces = ["weapon-familiarity"] },
  { race = "ref/race/gnome", replaces = ["weapon-familiarity"] },
  { race = "ref/race/half-elf", replaces = ["adaptability"] },
  { race = "ref/race/half-orc", replaces = ["weapon-familiarity"] },
  { race = "ref/race/halfling", replaces = ["weapon-familiarity"] },
  { race = "ref/race/human", replaces = ["skilled"], gives = { senses = [{ sense = "darkvision", range = 60 }] } },
]
+++

**Race Point (RP) cost:** 2 RP

Characters with this trait are at home in gloomy conditions. Whenever these characters benefit from
concealment or full concealment due to darkness or dim light, they gain a +2 racial bonus on
Intimidate, Perception, and Stealth checks.

Dwarves can take this trait in place of the greed and stonecunning traits. Elves, gnomes, halflings,
and half-orcs can take this trait in place of weapon familiarity. Half-elves can take this trait in
place of adaptability. Humans can take this trait in place of the skilled trait, also gaining
darkvision to a range of 60 feet.
