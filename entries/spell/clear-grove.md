+++
id = "ref/spell/clear-grove"
kind = "spell"
title = "Clear Grove"
aon = "SpellDisplay.aspx?ItemName=Clear%20Grove"
source_ids = ["heroes-of-the-wild"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "clear_grove", path = "json/spells2.json" },
]
[[sources]]
publication = "heroes-of-the-wild"
page = "30"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "10 minutes"
components = "V, S, M/DF (a miniature hoe)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "20-ft.-radius clearing" },
]
duration = "2 hours/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Clear thick vegetation in a 20-ft. radius. Plants move back when it ends.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Hunter, Ranger\
3: Druid, Shaman, Witch
Casting time: 10 minutes
Components: V, S, M/DF (a miniature hoe)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 2 hours/level (D)
Saving throw: none
Spell resistance: no
Effect: 20-ft.-radius clearing
:::

Trees, shrubs, and other thick vegetation move out of the spell's area. The affected area is cleared
of all vegetation thick enough to provide cover or concealment. This also creates a hole in any tree
canopy, allowing sunlight to pass through. Affected trees and undergrowth form a 5-foot-wide ring
along the edge of the clearing, which may provide cover or concealment based on the thickness of the
vegetation (at the GM's discretion).

This spell doesn't affect creatures of the plant type. The spell can affect vegetation altered with
spells of equal or lower level (such as entangle or spike growth). When the spell ends, the trees
and undergrowth move back to their original places unless they're destroyed or somehow restrained
(the amount of time this takes is subject to the GM's discretion).
