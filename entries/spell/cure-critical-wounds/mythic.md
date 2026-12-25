+++
id = "ref/spell/cure-critical-wounds/mythic"
kind = "rule"
title = "Cure Critical Wounds, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/cure-critical-wounds", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "89"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Cures 8d8 + 2/level (max +40) and 4 ability damage. The target picks the ability damage.", written = true }
+++

The damage cured increases to 8d8 points of damage + 2 points per caster level (maximum +40). The
spell cures up to 4 points of ability damage if the target is a living creature. The target chooses
what types of ability damage are cured.
