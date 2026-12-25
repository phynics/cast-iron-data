+++
id = "ref/spell/contagion/mythic"
kind = "rule"
title = "Contagion, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/contagion", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "89"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Target passes on the disease by touch or blows. Those saves are at DC - 4.", written = true }
+++

The affected target is highly contagious. Any creature it touches or that touches it with natural
weapons or unarmed strikes must save or contract the disease. The save DC for these targets is equal
to the spell's DC - 4. The target can't spread this disease to you.

_Augmented (7th):_ If you expend five uses of mythic power, the spell targets every living creature
within a 1-mile radius. You can select one creature per caster level within your line of sight;
these creatures are unaffected by the spell.
