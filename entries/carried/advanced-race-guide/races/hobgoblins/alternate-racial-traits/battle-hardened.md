+++
id = "ref/carried/advanced-race-guide/races/hobgoblins/alternate-racial-traits/battle-hardened"
kind = "racial_trait"
title = "Battle-Hardened"
source_ids = ["advanced-race-guide"]
section = ["Races", "Hobgoblins", "Alternate Racial Traits"]
tags = ["alternate", "hobgoblin"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Hobgoblins/Alternate Racial Traits/Battle-Hardened", path = "advanced_race_guide/racial_trait/hobgoblin/battle-hardened.json" },
]
relations = [
  { kind = "part", target = "ref/race/hobgoblin", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "120"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/hobgoblin", replaces = ["sneaky"] },
]
+++

Incessant drills make defense second nature to some hobgoblins. Hobgoblins with this racial trait
gain a +1 bonus to CMD. This racial trait replaces sneaky.
