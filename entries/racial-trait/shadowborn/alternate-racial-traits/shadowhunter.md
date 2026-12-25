+++
id = "ref/racial-trait/shadowborn/alternate-racial-traits/shadowhunter"
kind = "racial_trait"
title = "Shadowhunter"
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
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["weapon-familiarity"] },
  { race = "ref/race/elf", replaces = ["weapon-familiarity"] },
  { race = "ref/race/gnome", replaces = ["weapon-familiarity"] },
  { race = "ref/race/half-elf", replaces = ["elven-immunities"] },
  { race = "ref/race/half-orc", replaces = ["weapon-familiarity"] },
  { race = "ref/race/halfling", replaces = ["weapon-familiarity"] },
  { race = "ref/race/human", replaces = ["bonus-feat"], note = "The human also gains Iron Will as a bonus feat." },
]
+++

**Race Point (RP) cost:** 2 RP

Those who understand the connection between shadows and the Negative Energy Plane know how to fight
the spirits of darkness. Characters with this trait deal 50% weapon damage to incorporeal creatures
when using nonmagical weapons (including natural and unarmed attacks), as if using magic weapons.
They also gain a +2 bonus on saving throws to remove negative levels, and recover physical ability
damage from attacks by undead creatures at a rate of 2 points per ability score per day (rather than
the normal 1 point per ability score per day).

Dwarves, elves, gnomes, half-orcs, and halflings can take this trait in place of weapon familiarity.
Half-elves can take this trait in place of elven immunities. Humans can take this trait in place of
their bonus feat, also gaining [Iron Will](ref/feat/iron-will) as a bonus feat.
