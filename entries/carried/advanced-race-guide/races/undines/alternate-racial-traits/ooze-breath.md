+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/ooze-breath"
kind = "racial_trait"
title = "Ooze Breath"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Ooze Breath", path = "advanced_race_guide/racial_trait/undine/ooze_breath.json" },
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

Some undines' outsider heritage can be traced to ooze mephits. These undines have a breath weapon
that is a 5-foot cone of slime usable once per day. The slime deals 1d4 points of acid damage per
two character levels (maximum 5d4) and sickens creatures in the area for 3 rounds. A successful
Reflex saving throw (DC 10 + 1/2 the undine's level + the undine's Constitution modifier) halves the
damage and negates the sickened effect. This racial trait replaces the
[spell-like ability](ref/umr/spell-like-abilities) racial trait.
