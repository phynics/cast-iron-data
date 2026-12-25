+++
id = "ref/spell/fireball/mythic"
kind = "rule"
title = "Fireball, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/fireball", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "94"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Deals d10s, and can set creatures on fire. Burning deals 2d6 a round.", written = true }
+++

The damage dealt increases to 1d10 points of fire damage per caster level (maximum 10d10). Any
creature that fails its Reflex saving throw catches on fire, taking 2d6 points of fire damage each
round until the fire is extinguished. Attempts to extinguish this fire use the spell's save DC.

_Augmented (6th):_ If you expend two uses of mythic power, the maximum damage increases to 20d10,
the area increases to a 40-foot radius spread, and any fire damage dealt by the spell bypasses fire
resistance and fire immunity.
