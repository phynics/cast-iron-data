+++
id = "ref/spell/illusory-maze"
kind = "spell"
title = "Illusory Maze"
aon = "SpellDisplay.aspx?ItemName=Illusory%20Maze"
source_ids = ["inner-sea-monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "illusory_maze", path = "json/spells14.json" },
]
access = [
  { who = "ref/monster/minotaur", strength = "common" },
  { who = "ref/faith/baphomet", strength = "common" },
]
[[sources]]
publication = "inner-sea-monster-codex"
page = "41"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "20-ft.-radius spread" },
]
duration = "1 round/level"
saving_throw = "Will disbelief (if interacted with)"
spell_resistance = "yes"
summary = { text = "Glass maze illusion forces roundabout movement. No diagonal moves for believers.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Arcanist, Bard, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level
Saving throw: Will disbelief (if interacted with)
Spell resistance: yes
Area: 20-ft.-radius spread
Subschool: figment
:::

This spell creates the illusion of a translucent, ever-changing maze of glass in the target area.
Creatures in the area who believe the maze to be real cannot move more than 5 feet continuously in
any one direction and can't move diagonally, forcing them to take a circuitous route to their
destination.
