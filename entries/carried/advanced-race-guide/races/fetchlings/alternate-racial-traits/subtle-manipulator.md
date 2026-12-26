+++
id = "ref/carried/advanced-race-guide/races/fetchlings/alternate-racial-traits/subtle-manipulator"
kind = "racial_trait"
title = "Subtle Manipulator"
source_ids = ["advanced-race-guide"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Fetchlings/Alternate Racial Traits/Subtle Manipulator", path = "advanced_race_guide/racial_trait/fetchling/subtle_manipulator.json" },
]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "109"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", changes = ["spell-like-abilities"], note = "Replaces only disguise self." },
]
+++

Rather than taking on the forms of others, some fetchling are adept at destroying the memories of
other creatures. Instead of gaining _[disguise self](ref/spell/disguise-self)_ as a
[spell-like ability](ref/umr/spell-like-abilities), such fetchlings can use
_[memory lapse](ref/spell/memory-lapse)_ once per day as a spell-like ability. For this ability, a
fetchling's caster level is equal to his total Hit Dice. This racial trait modifies the spell-like
ability racial trait.
