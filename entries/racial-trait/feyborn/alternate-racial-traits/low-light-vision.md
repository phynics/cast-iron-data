+++
id = "ref/racial-trait/feyborn/alternate-racial-traits/low-light-vision"
kind = "racial_trait"
title = "Low-Light Vision"
source_ids = ["heroes-of-the-wild"]
section = ["Races", "Feyborn", "Alternate Racial Traits"]
tags = ["alternate", "dwarf", "half orc", "human"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "heroes-of-the-wild"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["darkvision"] },
  { race = "ref/race/half-orc", replaces = ["darkvision"] },
  { race = "ref/race/human", replaces = ["skilled"], gives = { traits = ["ref/racial-trait/feyborn/alternate-racial-traits/fey-magic", "ref/racial-trait/feyborn/alternate-racial-traits/fey-thoughts"] } },
]
gives = { senses = [{ sense = "low-light vision" }] }
+++

**Race Point (RP) cost:** 1 RP

Many feyborn have low-light vision. Races that normally have darkvision (such as dwarves and
half-orcs) can take low-light vision in place of darkvision. In the case of humans, this trait
replaces the skilled trait (and the human also gains
[fey magic](ref/racial-trait/feyborn/alternate-racial-traits/fey-magic) and
[fey thoughts](ref/racial-trait/feyborn/alternate-racial-traits/fey-thoughts)).
