+++
id = "ref/spell/dispel-magic/mythic"
kind = "rule"
title = "Dispel Magic, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/dispel-magic", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "92"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "End two spells and heal; counterspell rolls twice. Heals 1d4 per level of one spell.", written = true }
+++

When used as a targeted dispel, this spell can end two spells affecting the target instead of just
one. If the targeted dispel successfully dispels at least one spell, you heal 1d4 points of damage
for every spell level of the dispelled spell. If you dispel two spells, this healing applies only to
the highest-level spell dispelled. If you use this spell to counterspell, roll your dispel check
twice and take the higher result.
