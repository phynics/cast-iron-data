+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/acid-breath"
kind = "racial_trait"
title = "Acid Breath"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Acid Breath", path = "advanced_race_guide/racial_trait/undine/acid_breath.json" },
]
relations = [
  { kind = "part", target = "ref/race/undine", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "174"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/undine", replaces = ["spell-like-ability"] },
]
+++

Undines whose outsider heritage can be traced to a water mephit can wield acid as a weapon. Such an
undine has a breath weapon that is a 5-foot cone of acidic water usable once per day. The breath
deals 1d8 points of acid damage per two character levels (maximum 5d8). A Reflex saving throw (DC
10 + 1/2 the undine's level + the undine's Constitution modifier) halves the damage. This racial
trait replaces the [spell-like ability](ref/umr/spell-like-abilities) racial trait.
