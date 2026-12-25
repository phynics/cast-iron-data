+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/nereid-fascination"
kind = "racial_trait"
title = "Nereid Fascination"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Nereid Fascination", path = "advanced_race_guide/racial_trait/undine/nereid_fascination.json" },
]
relations = [
  { kind = "part", target = "ref/race/undine", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "175"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/undine", replaces = ["spell-like-ability"] },
]
+++

Some undines can trace their ancestry to nereids as well as to outsiders. Once per day as a standard
action, such an undine can create a 20-foot-radius aura that causes humanoids within the aura's
range to become fascinated with her for a number of rounds equal to 1/2 the undine's character level
(minimum 1). Targets may resist with a Will save (DC 10 + 1/2 the undine's level + the undine's
Charisma modifier). This is a supernatural ability. This racial trait replaces the
[spell-like ability](ref/umr/spell-like-abilities) racial trait.
