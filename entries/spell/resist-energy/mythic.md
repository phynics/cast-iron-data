+++
id = "ref/spell/resist-energy/mythic"
kind = "rule"
title = "Resist Energy, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/resist-energy", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "105"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "+4 on saves vs that energy; can shield an ally too. Ally gains resistance for 1 round.", written = true }
+++

The target gains a +4 bonus on saves against effects that deal damage of the selected energy type.
Once each round as a free action, the target can choose one adjacent ally to gain energy resistance
5 against the chosen energy type for 1 round. This increases to energy resistance 10 at caster level
7 and energy resistance 15 at caster level 11.
