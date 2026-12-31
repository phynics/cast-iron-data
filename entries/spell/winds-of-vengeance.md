+++
id = "ref/spell/winds-of-vengeance"
kind = "spell"
title = "Winds of Vengeance"
aon = "SpellDisplay.aspx?ItemName=Winds%20of%20Vengeance"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "winds_of_vengeance", path = "json/spells16.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "256"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["air"]
levels = [
  { class = "Arcanist", level = 9 },
  { class = "Cleric", level = 9 },
  { class = "Druid", level = 9 },
  { class = "Oracle", level = 9 },
  { class = "Shaman", level = 9 },
  { class = "Sorcerer", level = 9 },
  { class = "Wizard", level = 9 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "You can fly and attack with wind.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 9: Arcanist, Cleric, Druid, Oracle, Shaman, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
Descriptors: air
:::

You surround yourself with a buffeting shroud of supernatural, tornado-force winds. These winds
grant you a fly speed of 60 feet with perfect maneuverability. Neither your armor nor your load
affects this fly speed. The winds shield you from any other [wind effects](ref/rule/winds), and form
a shell of breathable air around you, allowing you to fly and breathe underwater or in outer space.
Ranged weapons (including giant-thrown boulders, siege weapon projectiles, and other massive ranged
weapons) passing through the winds are deflected by the winds and automatically miss you. Gases and
most gaseous breath weapons cannot pass though the winds.

In addition, when a creature hits you with a melee attack, you can shape your winds so they lash out
at that creature as an immediate action. The creature must make a Fortitude saving throw or take 5d8
points of bludgeoning damage and be knocked prone (if on the ground). On a failed save, Huge flying
creatures are checked and Large-sized or smaller flying creatures are blown away instead of knocked
prone. On a successful save, the damage is halved and the creature is not knocked prone (or checked
or blown away).
