+++
id = "ref/carried/advanced-race-guide/races/hobgoblins/alternate-racial-traits/bandy-legged"
kind = "racial_trait"
title = "Bandy-Legged"
source_ids = ["advanced-race-guide"]
section = ["Races", "Hobgoblins", "Alternate Racial Traits"]
tags = ["alternate", "hobgoblin"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Hobgoblins/Alternate Racial Traits/Bandy-Legged", path = "advanced_race_guide/racial_trait/hobgoblin/bandy-legged.json" },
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
  { race = "ref/race/hobgoblin", changes = ["normal-speed"], gives = { speeds = { land = 20 } } },
]
+++

Bandy-legged hobgoblins have an even more exaggerated stature than other hobgoblins, with bowed legs
and massive shoulders. Hobgoblins with this racial trait gain a +2 racial bonus on Climb and Ride
checks, and a +2 racial bonus to their CMD against bull rush or trip attempts while on solid ground.
The base speed of bandy-legged hobgoblins is reduced to 20 feet.
