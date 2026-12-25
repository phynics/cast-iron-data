+++
id = "ref/spell/heal/mythic"
kind = "rule"
title = "Heal, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/heal", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "97"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Healing rises to 15 hp/level (maximum 225). Augmented: adds restoration.", written = true }
+++

The damage cured increases to 15 points of damage per caster level (maximum 225 points).

_Augmented:_ If you expend two uses of mythic power, the spell also acts as
[restoration](ref/spell/restoration).
