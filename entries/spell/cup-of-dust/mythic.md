+++
id = "ref/spell/cup-of-dust/mythic"
kind = "rule"
title = "Cup of Dust, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/cup-of-dust", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "89"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Failed save: 1d6 nonlethal per tier at once. Potions and drinks give no benefit.", written = true }
+++

On a failed save, the target immediately takes 1d6 points of nonlethal damage per tier. Add your
tier to the DC of any further Constitution checks the target attempts to resist dehydration as part
of this spell's effects. While the curse is in effect, the target gains no benefit from any spell,
effect, or item that requires drinking, such as potions and elixirs (though these are still used up
when the target drinks them).
