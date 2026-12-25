+++
id = "ref/spell/power-word-stun/mythic"
kind = "rule"
title = "Power Word Stun, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/power-word-stun", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "104"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Target's hit points count as 5 x your tier lower. Higher hp targets are dazed 1 round.", written = true }
+++

Treat the target's current hit point total as though it were lowered by 5 times your tier. For
example, a 3rd-tier archmage casting this spell would affect a creature with 60 hp as though it had
45 hp, and the spell would last an additional 2d4 rounds.

You can target a creature with more hit points than this spell could normally affect, causing it to
become dazed for 1 round.

_Augmented (6th):_ If you expend three uses of mythic power, the magic of the word lingers around
the target. Until the beginning of your next turn, if the target's hit points are reduced enough to
put it in a lower category for the spell's effects, the spell affects the creature according to its
new hit point total. For example, a creature in the 101 to 150 hp category reduced to 80 hp is
immediately stunned for an additional 1d4 rounds. The spell's effects don't diminish if the target
regains hit points.
