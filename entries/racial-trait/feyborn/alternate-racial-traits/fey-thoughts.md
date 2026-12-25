+++
id = "ref/racial-trait/feyborn/alternate-racial-traits/fey-thoughts"
kind = "racial_trait"
title = "Fey Thoughts"
source_ids = ["heroes-of-the-wild"]
section = ["Races", "Feyborn", "Alternate Racial Traits"]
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
publication = "heroes-of-the-wild"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["hatred"] },
  { race = "ref/race/elf", replaces = ["weapon-familiarity"] },
  { race = "ref/race/gnome", replaces = ["weapon-familiarity"] },
  { race = "ref/race/half-elf", replaces = ["multitalented"] },
  { race = "ref/race/half-orc", replaces = ["weapon-familiarity"] },
  { race = "ref/race/halfling", replaces = ["fearless"] },
  { race = "ref/race/human", replaces = ["skilled"], gives = { senses = [{ sense = "low-light vision" }], traits = ["ref/racial-trait/feyborn/alternate-racial-traits/fey-magic", "ref/racial-trait/feyborn/alternate-racial-traits/low-light-vision"] } },
]
+++

**Race Point (RP) cost:** 1 RP

The character sees the world more like a native of the First World. Select two of the following
skills: Acrobatics, Bluff, Climb, Diplomacy, Disguise, Escape Artist, Fly, Knowledge (nature),
Perception, Perform, Sense Motive, Sleight of Hand, Stealth, Swim, or Use Magic Device. The selected
skills are always class skills for the character.

A dwarf can take this trait in place of hatred. An elf, gnome, or half-orc can take this trait in
place of racial weapon familiarity. A half-elf can take this trait in place of multitalented. A
halfling can take it in place of fearless. In the case of humans, this trait replaces the skilled
trait (and the human also gains
[fey magic](ref/racial-trait/feyborn/alternate-racial-traits/fey-magic) and
[low-light vision](ref/racial-trait/feyborn/alternate-racial-traits/low-light-vision)).
