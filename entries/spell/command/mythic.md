+++
id = "ref/spell/command/mythic"
kind = "rule"
title = "Command, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/command", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "88"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Command 1 creature/level; a save still staggers.", written = true }
+++

You can target up to one creature per level, each of which must receive the same command. Creatures
that succeed at their saving throws are staggered for 1 round (this is a mind-affecting effect).
