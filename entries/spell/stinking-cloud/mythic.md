+++
id = "ref/spell/stinking-cloud/mythic"
kind = "rule"
title = "Stinking Cloud, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/stinking-cloud", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "109"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Sickness lingers longer, even for those who save. A failed save sickens for 1 hour.", written = true }
+++

Creatures that succeed at their saves are sickened while they remain in the cloud and for 1d4+1
rounds after they leave. Creatures that fail their saves continue to be sickened for 1 hour after
leaving the cloud.
