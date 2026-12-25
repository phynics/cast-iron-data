+++
id = "ref/spell/commune-with-plane"
kind = "spell"
title = "Commune with Plane"
aon = "SpellDisplay.aspx?ItemName=Commune%20with%20Plane"
source_ids = ["planar-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "commune_with_plane", path = "json/spells12.json" },
]
[[sources]]
publication = "planar-adventures"
page = "39"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Cleric", level = 5 },
  { class = "Hunter", level = 4 },
  { class = "Oracle", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Ranger", level = 4 },
  { class = "Summoner", level = 5 },
  { class = "Unchained Summoner", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 5 },
]
casting_time = "10 minutes"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Learn about local planar terrain.", publication = "planar-adventures", page = "34" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 4: Hunter, Ranger\
5: Cleric, Oracle, Psychic, Summoner, Unchained Summoner, Warpriest, Witch
Casting time: 10 minutes
Components: V, S
Range: personal
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: you
:::

You become one with the plane around you, attaining knowledge of the surrounding territory. You
instantly gain knowledge of as many as three facts from among the following subjects: areas with
different planar traits, the layout and topography of local terrain, local divine influences, planar
phenomena, portals between planes, presence of creatures native to the plane, presence of powerful
non-native creatures, the general state of the plane, or valuable planar substances.

On standard planes, the spell operates with a radius of 1 mile per caster level. On demiplanes, the
spell is less powerful, and its radius is limited to 100 feet per caster level. This spell has no
effect when cast on the Material Plane.
