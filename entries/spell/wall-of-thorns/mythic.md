+++
id = "ref/spell/wall-of-thorns/mythic"
kind = "rule"
title = "Wall of Thorns, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/wall-of-thorns", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "112"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Wall hurts more and grapples creatures next to it. Augmented: grabs others in 10 ft.", written = true }
+++

The damage dealt increases to 30 minus the creature's AC. Any creature adjacent to the wall is
automatically grappled by it. Any creature that begins its turn grappled by the wall takes 2d6
points of damage. Half of this damage is bludgeoning, and the other half is piercing. For the
purpose of escaping this grapple, the wall's CMD is 10 + your caster level + your tier.

_Augmented (6th):_ If you expend two uses of mythic power, the wall automatically grapples creatures
other than you within 10 feet. Any creature grappled by the wall takes 2d6 points of bleed damage.
If a creature doesn't escape the wall's grapple, on its next turn the wall automatically pins it.
