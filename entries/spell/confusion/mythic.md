+++
id = "ref/spell/confusion/mythic"
kind = "rule"
title = "Confusion, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/confusion", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "89"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Confusion results add penalties and more damage. Augmented: one rolls twice a round.", written = true }
+++

Roll on the table below instead of the non-mythic version at the start of each subject's turn to see
what it does in that round.

|d%|Behavior|
| --- | --- |
|01-25|Subject acts normally, but takes a -2 penalty on all attack rolls, skill checks, and ability checks until its next turn.|
|26-50|Subject does nothing but babble incoherently, and takes a -4 penalty to AC until its next turn.|
|51-75|Subject deals 2d8 points of damage + Str modifier to self with item in hand.|
|76-100|Subject attacks nearest ally (for this purpose, a familiar counts as an ally).|

_Augmented:_ If you expend two uses of mythic power when casting the spell, you force one affected
creature per round to roll on the table twice and take the higher result.
