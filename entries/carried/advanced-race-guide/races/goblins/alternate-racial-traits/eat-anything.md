+++
id = "ref/carried/advanced-race-guide/races/goblins/alternate-racial-traits/eat-anything"
kind = "racial_trait"
title = "Eat Anything"
source_ids = ["advanced-race-guide"]
section = ["Races", "Goblins", "Alternate Racial Traits"]
tags = ["alternate", "goblin"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Goblins/Alternate Racial Traits/Eat Anything", path = "advanced_race_guide/racial_trait/goblin/eat_anything.json" },
]
relations = [
  { kind = "part", target = "ref/race/goblin", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "115"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/goblin", replaces = ["skilled"] },
]
+++

Raised with little or no proper food, many goblins have learned to survive by eating whatever they
happen across and can digest nearly anything without getting sick. Goblins with this trait gain a +4
on Survival checks to forage for food and a +4 racial bonus on saves versus effects that cause the
nauseated or sickened conditions. This racial trait replaces skilled.
