+++
id = "ref/spell/inflict-light-wounds/mythic"
kind = "rule"
title = "Inflict Light Wounds, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/inflict-light-wounds", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "99"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "2d8 + 2/level damage (max +10); failed save sickens. Sickened 1 round/level (max 5).", written = true }
+++

The damage dealt increases to 2d8 points of damage + 2 points per caster level (maximum +10). A
living target is sickened for 1 round per caster level (maximum 5 rounds) if it fails its saving
throw.
