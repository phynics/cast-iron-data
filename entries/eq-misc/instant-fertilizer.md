+++
id = "ref/eq-misc/instant-fertilizer"
kind = "item"
title = "Instant fertilizer"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "instant_fertilizer", path = "json/equipment_misc2.json" },
]
access = [
  { who = "ref/monster/derro", strength = "common" },
  { who = "ref/race/duergar", strength = "common" },
  { name = "Dark folk", strength = "common" },
]
[[sources]]
publication = "alchemy-manual"
page = "11"

[fields]
kind = "item"
category = "Miscellaneous Equipment"
price = "20 gp"
weight = "4 lbs."
+++

::: statblock
Price: 20 gp
Weight: 4 lbs.
Category: Alchemical Tools
:::

This ruby-red earth can be sprinkled over a 5-foot patch of ground as a standard action that
provokes attacks of opportunity. Non-creature plants and fungi in the area grow with alarming speed,
and the ground becomes weedy, [difficult terrain](ref/rule/terrain-and-obstacles) for non-plant
creatures. Any non-plant creature in the square must succeed at a DC 15 Reflex save or it becomes
[entangled](ref/rule/entangled) by the surging plants. Any plant creature in the affected square is
healed of 1d6 points of damage.

::: statblock
Spontaneous Alchemy Recipe: [(15 magnesium + 20 phosphorus + 10 salt)/calcination](ref/rule/spontaneous-alchemy)
Craft DC: 20
Time: 1 hour
Tools: [crucible](ref/eq-misc/crucible)
Type: alchemical tool
:::
