+++
id = "ref/spell/fire-snake/mythic"
kind = "rule"
title = "Fire Snake, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/fire-snake", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "94"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "d10 damage/level; a fiery snake grapples on a fail. Augment to pin instead of grapple.", written = true }
+++

The damage dealt increases to 1d10 points of damage per level (maximum 15d10). Any creature that
fails its saving throw against the spell is grappled by a snake made of fire that lasts for 1 round
per caster level. The snake can be dispelled, but not attacked. A grappled creature takes 1d10
points of fire damage on your turn each round. The snake's CMB is equal to your caster level plus
your tier, and its CMD is equal to its CMB + 10.

_Augmented (6th):_ If you expend two uses of mythic power, the maximum damage increases to 20d10,
and any creature that fails its saving throw against the spell is pinned instead of grappled.
