+++
id = "ref/spell/tireless-pursuit"
kind = "spell"
title = "Tireless Pursuit"
aon = "SpellDisplay.aspx?ItemName=Tireless%20Pursuit"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tireless_pursuit", path = "json/spells10.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "249"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Ranger", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M (a hard biscuit)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 hour/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Ignore fatigue while hustling.", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Hunter, Inquisitor, Ranger
Casting time: 1 standard action
Components: V, S, M (a hard biscuit)
Range: personal
Duration: 1 hour/level (D)
Saving throw: none
Spell resistance: no
Target: you
:::

You harden your body against the stresses of long travel. You halve the damage caused by
[hustling and forced marching](ref/rule/overland-movement). In addition, for the duration of the
spell you ignore any fatigue caused by such travel. Once the spell ends, if you still have any
nonlethal damage caused by the hustling or forced march, you become fatigued, or exhausted if
already fatigued.
