+++
id = "ref/racial-trait/feyborn/alternate-racial-traits/fey-magic"
kind = "racial_trait"
title = "Fey Magic"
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
  { race = "ref/race/dwarf", replaces = ["greed", "stonecunning"] },
  { race = "ref/race/elf", replaces = ["keen-senses"] },
  { race = "ref/race/gnome", replaces = ["obsessive"] },
  { race = "ref/race/half-elf", replaces = ["keen-senses"] },
  { race = "ref/race/half-orc", replaces = ["orc-ferocity"] },
  { race = "ref/race/halfling", replaces = ["keen-senses"] },
  { race = "ref/race/human", replaces = ["skilled"], gives = { senses = [{ sense = "low-light vision" }], traits = ["ref/racial-trait/feyborn/alternate-racial-traits/fey-thoughts", "ref/racial-trait/feyborn/alternate-racial-traits/low-light-vision"] } },
]
+++

**Race Point (RP) cost:** 2 RP

The character has a mystic connection to one terrain type, selected from the ranger's favored
terrain list. The character selects three 0-level druid spells and one 1st-level druid spell. If the
character has a Charisma score of 11 or higher, when in the selected terrain, she gains these spells
as spell-like abilities that can be cast once per day. The caster level for these effects is equal
to the user's character level. The DC for the spell-like abilities is equal to 10 + the spell's
level + the user's Charisma modifier. These spells are treated as being from a fey source for the
purposes of the druid's resist nature's lure class feature and similar abilities.

A dwarf can take this trait in place of greed and stonecunning. An elf, half-elf, or halfling can
take this trait in place of keen senses. A gnome can take this trait in place of obsessive. A
half-orc can take it in place of orc ferocity. A human can take it in place of skilled. A human who
replaces skilled with fey magic also gains
[fey thoughts](ref/racial-trait/feyborn/alternate-racial-traits/fey-thoughts) and
[low-light vision](ref/racial-trait/feyborn/alternate-racial-traits/low-light-vision).
