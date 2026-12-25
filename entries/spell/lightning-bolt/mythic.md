+++
id = "ref/spell/lightning-bolt/mythic"
kind = "rule"
title = "Lightning Bolt, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/lightning-bolt", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "100"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "d8 damage per level; a failed save staggers. Augment to bend the line and stun.", written = true }
+++

The damage dealt increases to 1d8 points of electricity damage per caster level (maximum 10d8). Any
creature that fails its save is staggered for 1 round.

_Augmented (3rd):_ If you expend two uses of mythic power, you can bend the line of the spell once
up to 90 degrees. Any creature that fails its save is stunned for 1 round.
