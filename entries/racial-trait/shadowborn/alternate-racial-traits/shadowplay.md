+++
id = "ref/racial-trait/shadowborn/alternate-racial-traits/shadowplay"
kind = "racial_trait"
title = "Shadowplay"
source_ids = ["blood-of-shadows"]
section = ["Races", "Shadowborn", "Alternate Racial Traits"]
tags = ["alternate", "dwarf", "elf", "gnome", "half orc", "halfling"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
  { kind = "part", target = "ref/race/elf", label = "alternate" },
  { kind = "part", target = "ref/race/gnome", label = "alternate" },
  { kind = "part", target = "ref/race/half-orc", label = "alternate" },
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "5"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["greed"] },
  { race = "ref/race/elf", replaces = ["elven-magic"], note = "The elf also gains the spell-like abilities racial trait of fetchlings." },
  { race = "ref/race/gnome", replaces = ["gnome-magic"] },
  { race = "ref/race/half-orc", replaces = ["intimidating"], gives = { traits = ["ref/racial-trait/gnome/illusion-resistance"] } },
  { race = "ref/race/halfling", replaces = ["weapon-familiarity"] },
]
+++

**Race Point (RP) cost:** 1 RP

Some illusionists are experts in manipulating light and darkness. Characters with this trait cast
spells with the darkness, light, or shadow descriptor at +1 caster level.

Dwarves can take this trait in place of greed. Elves can take this trait in place of elven magic,
also gaining the [fetchling's](ref/race/fetchling) spell-like abilities racial trait. Gnomes can
take this trait in place of gnome magic. Halflings can take this trait in place of weapon
familiarity. Half-orcs can take this trait in place of intimidating, also gaining the gnome's
[illusion resistance](ref/racial-trait/gnome/illusion-resistance) racial trait.
