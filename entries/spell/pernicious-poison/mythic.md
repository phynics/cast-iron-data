+++
id = "ref/spell/pernicious-poison/mythic"
kind = "rule"
title = "Pernicious Poison, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/pernicious-poison", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "103"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "One more save to cure poison; +1 ability damage. Augmented, the save penalty is -8.", written = true }
+++

The number of successful saving throws needed to cure a poison increases by one. If the poison deals
ability damage on a failed saving throw, that ability damage increases by 1.

_Augmented (6th):_ If you expend two uses of mythic power, the target's penalty on saves against
poison increases to -8, and the penalty for attempting to cure the target with skill or magic
increases to -8.

If you expend three uses of mythic power, the poison bypasses the creature's poison immunity (this
doesn't affect poison immunity from not having a Constitution score).
