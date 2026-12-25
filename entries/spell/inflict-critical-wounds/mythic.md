+++
id = "ref/spell/inflict-critical-wounds/mythic"
kind = "rule"
title = "Inflict Critical Wounds, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/inflict-critical-wounds", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "98"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "8d8 +2/level (max +40); may sicken the living. Sickened 1 round per level.", written = true }
+++

The damage dealt increases to 8d8 points of damage + 2 points per caster level (maximum +40). A
living target is sickened for 1 round per caster level (maximum 20 rounds) if it fails its saving
throw.
