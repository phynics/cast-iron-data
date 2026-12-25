+++
id = "ref/spell/power-word-blind/mythic"
kind = "rule"
title = "Power Word Blind, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/power-word-blind", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "103"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Target's hit points count as 5 x your tier lower. Higher hp: 20% miss for 1d4 rounds.", written = true }
+++

Treat the target's current hit point total as though it were lowered by 5 times your tier. For
example, a 3rd-tier archmage casting mythic power word blind would affect a creature with 60 hp as
though it had 45 hp, and the spell would permanently blind the target.

You can target a creature with more hit points than this spell could normally affect, causing it to
treat all opponents as though they had concealment (20% miss chance) for 1d4 rounds.

_Augmented (3rd):_ If you expend two uses of mythic power, the magic of the word lingers around the
target. Until the beginning of your next turn, if the target's hit points are reduced enough to put
it in a lower category for the spell's effects, the spell affects the creature according to its new
hit point total. For example, a creature in the 101 to 200 hp category reduced to 80 hp immediately
becomes blinded for 1d4+1 minutes instead of 1d4+1 rounds. The spell's effects don't diminish if the
target regains hit points.
