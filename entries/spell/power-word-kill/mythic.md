+++
id = "ref/spell/power-word-kill/mythic"
kind = "rule"
title = "Power Word Kill, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/power-word-kill", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "103"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Target's hit points count as 5 x your tier lower. Higher hp targets are exhausted.", written = true }
+++

Treat the target's current hit point total as though it were lowered by 5 times your tier. For
example, a 3rd-tier archmage casting mythic power word kill would instantly kill a creature with 85
hit points or fewer.

You can target a creature with more hit points than this spell could normally affect, causing it to
become exhausted.

_Augmented (6th):_ If you expend four uses of mythic power, the magic of the word lingers around the
target. Until the beginning of your next turn, if the target's hit point total drops to the point
that this spell would have killed it upon casting, it's instantly slain.
