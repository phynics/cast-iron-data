+++
id = "ref/spell/pox-pustules/mythic"
kind = "rule"
title = "Pox Pustules, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/pox-pustules", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "104"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Dex penalty becomes -6; the itching target bleeds. Scratching worsens the bleeding.", written = true }
+++

The Dexterity penalty increases to -6. The target takes 1 point of bleed damage each round. If the
target spends a move action scratching, increase its bleed damage each round by 1. If the bleeding
is stopped, scratching causes it to start again at 1 point of bleed per round.
