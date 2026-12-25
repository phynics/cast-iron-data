+++
id = "ref/spell/transmute-mud-to-rock"
kind = "spell"
title = "Transmute Mud to Rock"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "transmute_mud_to_rock", path = "json/spells10.json" },
]
[[sources]]
publication = "core-rulebook"
page = "361"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["earth"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Occultist", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (sand, lime, and water)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "up to two 10-ft. cubes/level (S)" },
]
duration = "permanent"
saving_throw = "see text"
spell_resistance = "no"
summary = { text = "Transforms two 10-ft. cubes per level.", publication = "core-rulebook", page = "230" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Arcanist, Druid, Hunter, Occultist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (sand, lime, and water)
Range: medium (100 ft. + 10 ft./level)
Duration: permanent
Saving throw: see text
Spell resistance: no
Area: up to two 10-ft. cubes/level (S)
Descriptors: earth
:::

This spell permanently transforms normal mud or quicksand of any depth into soft stone (sandstone or
a similar mineral).

Any creature in the mud is allowed a Reflex save to escape before the area is hardened to stone.

Transmute mud to rock counters and dispels [transmute rock to mud](ref/spell/transmute-rock-to-mud).
