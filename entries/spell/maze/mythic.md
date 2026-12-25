+++
id = "ref/spell/maze/mythic"
kind = "rule"
title = "Maze, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/maze", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "100"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "A phantom minotaur deals 2d8 + tier each round.", written = true }
+++

A spectral minotaur hunts the target trapped in the maze. Every round the creature fails to escape
from the maze, it takes 2d8 + your tier points of piercing and slashing damage from this phantom
opponent.
