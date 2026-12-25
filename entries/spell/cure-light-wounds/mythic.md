+++
id = "ref/spell/cure-light-wounds/mythic"
kind = "rule"
title = "Cure Light Wounds, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/cure-light-wounds", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "89"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Cures 2d8 +2/level (max +10) and 1 ability damage. The target picks which ability.", written = true }
+++

The damage cured increases to 2d8 points of damage + 2 points per caster level (maximum +10). The
spell cures up to 1 point of ability damage if the target is a living creature. The target chooses
what type of ability damage is cured.
