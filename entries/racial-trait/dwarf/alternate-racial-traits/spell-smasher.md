+++
id = "ref/racial-trait/dwarf/alternate-racial-traits/spell-smasher"
kind = "racial_trait"
title = "Spell Smasher"
source_ids = ["inner-sea-races"]
section = ["Races", "Dwarves", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "210"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["defensive-training", "hatred"] },
]
+++

Dwarven families who are threatened by hostile magic-users, especially those who face duergar foes,
train intently to thwart spellcasting. They gain a +1 racial bonus on attack rolls against creatures
in the process of casting spells or spell-like abilities. This racial trait replaces defensive
training and hatred.
