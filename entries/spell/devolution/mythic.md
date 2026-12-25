+++
id = "ref/spell/devolution/mythic"
kind = "rule"
title = "Devolution, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/devolution", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "91"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Eidolon loses a random evolution even if it saves.", written = true }
+++

The saving throw changes to Will (partial). If it succeeds at its save, the eidolon loses one
evolution, chosen at random.
