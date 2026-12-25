+++
id = "ref/spell/orb-of-the-void/mythic"
kind = "rule"
title = "Orb of the Void, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/orb-of-the-void", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "103"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Failed save gives 2 negative levels; success 1. Augmented: orb does not stop.", written = true }
+++

A creature that fails its save against the orb gains 2 negative levels rather than 1. A successful
Fortitude save reduces this to 1 negative level.

_Augmented (6th):_ If you expend two uses of mythic power, the orb doesn't automatically stop when
in enters a space with a living creature, but the saving throw DC decreases by 2 for each creature
after the first it affects each round.

An individual creature can be affected by the orb of the void only once per round, even if the orb
moves through its space more than once.
