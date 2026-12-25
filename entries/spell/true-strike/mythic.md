+++
id = "ref/spell/true-strike/mythic"
kind = "rule"
title = "True Strike, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/true-strike", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "110"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "The boosted attack ignores all damage reduction. Augmented: boosts two more attacks.", written = true }
+++

The affected attack bypasses all [damage reduction](ref/rule/damage-reduction).

_Augmented (2nd):_ If you expend two uses of mythic power, you gain a +10 insight bonus on your
second attack that round and a +5 insight bonus on your third attack that round. The second and
third attacks can be on your turn or on another creature's turn before your next turn (such as when
you attempt an attack of opportunity).
