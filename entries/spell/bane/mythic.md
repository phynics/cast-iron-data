+++
id = "ref/spell/bane/mythic"
kind = "rule"
title = "Bane, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/bane", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "85"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "The penalty also hits damage and all saves. Next attack or save: worse of two.", written = true }
+++

The -1 penalty applies on attack rolls, weapon damage rolls, and all saving throws. Each affected
creature must roll its next attack roll or saving throw twice and take the lower result.
