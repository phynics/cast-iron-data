+++
id = "ref/carried/advanced-race-guide/races/dwarves/alternate-racial-rules/alternate-racial-traits/stubborn"
kind = "racial_trait"
title = "Stubborn"
source_ids = ["advanced-race-guide"]
section = ["Races", "Dwarves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "dwarf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Dwarves/Alternate Racial Rules/Alternate Racial Traits/Stubborn", path = "advanced_race_guide/racial_trait/dwarf/stubborn.json" },
]
relations = [
  { kind = "part", target = "ref/race/dwarf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dwarf", replaces = ["hardy"] },
]
+++

Dwarves are renowned for their stubbornness. Dwarves with this racial trait receive a +2 racial
bonus on Will saves to resist spells and [spell-like abilities](ref/umr/spell-like-abilities) of the
enchantment (charm) and enchantment (compulsion) schools. In addition, if they fail such a save,
they receive another save 1 round later to prematurely end the effect (assuming it has a duration
greater than 1 round). This second save is made at the same DC as the first. If the dwarf has a
similar ability from another source (such as a rogue's slippery mind), he can only use one of these
abilities per round, but he can try the other on the second round if the first reroll ability fails.
This racial trait replaces hardy.
