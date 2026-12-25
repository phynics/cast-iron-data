+++
id = "ref/carried/advanced-race-guide/races/elves/alternate-racial-rules/alternate-racial-traits/envoy"
kind = "racial_trait"
title = "Envoy"
source_ids = ["advanced-race-guide"]
section = ["Races", "Elves", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "elf"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Elves/Alternate Racial Rules/Alternate Racial Traits/Envoy", path = "advanced_race_guide/racial_trait/elf/envoy.json" },
]
relations = [
  { kind = "part", target = "ref/race/elf", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "22"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/elf", replaces = ["elven-magic"] },
]
+++

Elves often have trouble relating to neighbors of other races, especially those with much shorter
lifespans. As a result, some are trained in minor magics that are particularly useful when dealing
with non-elves. Elves with this racial trait and an Intelligence score of 11 or higher gain the
following [spell-like abilities](ref/umr/spell-like-abilities) once per day:
_[comprehend languages](ref/spell/comprehend-languages)_, _[detect magic](ref/spell/detect-magic)_,
_[detect poison](ref/spell/detect-poison)_, and _[read magic](ref/spell/read-magic)_. The caster
level for these effects is equal to the elf's level. This racial trait replaces elven magic.
