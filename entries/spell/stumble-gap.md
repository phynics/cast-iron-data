+++
id = "ref/spell/stumble-gap"
kind = "spell"
title = "Stumble Gap"
aon = "SpellDisplay.aspx?ItemName=Stumble%20Gap"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stumble_gap", path = "json/spells15.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "247"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, F (miniature shovel costing 10 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "see text" },
]
duration = "1 round + 1 round/level"
saving_throw = "Reflex partial"
spell_resistance = "no"
summary = { text = "Small hole trips creatures.", publication = "advanced-players-guide", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, F (miniature shovel costing 10 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round + 1 round/level
Saving throw: Reflex partial
Spell resistance: no
Effect: see text
Subschool: creation
:::

You create a shallow extradimensional hole perfectly sized to trip anyone who steps within it. This
hole occupies a single 5-foot square with a depth of six inches. Any creature occupying the square
when you first create the hole, or who later steps into the square containing the hole, must make a
Reflex saving throw to avoid falling prone in an adjacent square and taking 1d6 points of damage. A
creature that makes its saving throw still stumbles ever so slightly and takes a -1 penalty on all
rolls and checks for 1 round. The spell has no effect on creatures adjacent to the square containing
the hole.
