+++
id = "ref/carried/advanced-race-guide/races/hobgoblins/alternate-racial-traits/magehunter"
kind = "racial_trait"
title = "Magehunter"
source_ids = ["advanced-race-guide"]
section = ["Races", "Hobgoblins", "Alternate Racial Traits"]
tags = ["alternate", "hobgoblin"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Hobgoblins/Alternate Racial Traits/Magehunter", path = "advanced_race_guide/racial_trait/hobgoblin/magehunter.json" },
]
relations = [
  { kind = "part", target = "ref/race/hobgoblin", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "121"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/hobgoblin", replaces = ["sneaky"] },
]
+++

Hobgoblins hate and fear arcane casters. A magehunter gains a +2 racial bonus on Spellcraft checks
made to identify a spell being cast and a +1 racial bonus on attack rolls against arcane
spellcasters. He only gains this bonus against creatures that use spells, and not against those that
only use [spell-like abilities](ref/umr/spell-like-abilities). This racial trait replaces sneaky.
