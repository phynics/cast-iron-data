+++
id = "ref/carried/advanced-race-guide/races/undines/alternate-racial-traits/terrain-chameleon"
kind = "racial_trait"
title = "Terrain Chameleon"
source_ids = ["advanced-race-guide"]
section = ["Races", "Undines", "Alternate Racial Traits"]
tags = ["alternate", "undine"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Undines/Alternate Racial Traits/Terrain Chameleon", path = "advanced_race_guide/racial_trait/undine/terrain_chameleon.json" },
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
  { race = "ref/race/undine", replaces = ["energy-resistance"] },
]
+++

Some undines can change their coloration to blend in with underwater terrain, mixing browns, grays,
and greens to resemble kelp or other natural water plants. As a standard action, an undine with this
racial trait can change her coloration, gaining a +4 bonus on Stealth checks in underwater
environments. She can return to normal as a free action. This racial trait replaces energy
resistance.
