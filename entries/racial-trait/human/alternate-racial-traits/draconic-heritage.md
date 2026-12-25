+++
id = "ref/racial-trait/human/alternate-racial-traits/draconic-heritage"
kind = "racial_trait"
title = "Draconic Heritage"
source_ids = ["legacy-of-dragons"]
section = ["Races", "Humans", "Draconic Racial Traits", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "11"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["skilled"] },
]
gives = { senses = [{ sense = "darkvision", range = 10 }, { sense = "low-light vision" }] }
+++

**Race Point (RP) cost:** 4 RP

At times, a human's family history can have a dragon's power bound to the bloodline. Humans with
this trait gain darkvision with a range of 10 feet and low-light vision. They can also ignore the
Charisma prerequisite for [Eldritch Heritage](ref/feat/eldritch-heritage) and any feat that has
Eldritch Heritage as a prerequisite, but can select only the draconic bloodline with these feats.
This replaces the bonus skill rank humans receive at each level.
