+++
id = "ref/spell/chain-lightning/mythic"
kind = "rule"
title = "Chain Lightning, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/chain-lightning", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "87"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "d10 damage; secondary targets keep the full save DC. Arcs within 30 ft. of any target.", written = true }
+++

This spell deals 1d10 points of damage per caster level (maximum 20d10) and the save DC isn't
reduced for secondary targets. Secondary targets have to be within 30 feet of any other target, not
necessarily the primary target.
