+++
id = "ref/spell/feast-of-ashes/mythic"
kind = "rule"
title = "Feast of Ashes, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/feast-of-ashes", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "93"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "1d6 nonlethal/tier on a failed save; no food aid. Also a higher DC against starving.", written = true }
+++

On a failed save, the target immediately takes 1d6 points of nonlethal damage per tier. Add your
tier to the DC of any further Constitution checks the target attempts to resist the effects of
starvation as part of this spell's effects. While the curse is in effect, the target gains no
benefit from any spell, effect, or item that requires eating, such as the food from a
[heroes' feast](ref/spell/heroes-feast) spell (though the food is still used up when the target eats
it).
