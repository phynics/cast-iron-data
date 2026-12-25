+++
id = "ref/eq-weapon/acid-neutralizer"
kind = "item"
title = "Acid neutralizer"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "acid_neutralizer", path = "json/equipment_weapons.json" },
]
access = [
  { name = "Nex", strength = "common" },
]
[[sources]]
publication = "alchemy-manual"
page = "23"

[fields]
kind = "item"
category = "Weapons"
price = "15 gp"
weight = "-"
+++

::: statblock
Price: 15 gp
Weight: -
Category: Alchemical Weapons
:::

This alkaline salt counteracts the properties of oozes' acid. You can apply acid neutralizer to a
piece of equipment such as a weapon or shield as a move action. For 1 minute afterward, any acid
damage that would be dealt to the protected equipment is reduced by 5 points. This does not reduce
acid damage dealt to you or unprotected equipment.

You can apply a dose of acid neutralizer to an adjacent ooze creature by emptying the container on
it. Treat this as a ranged touch attack that does not provoke attacks of opportunity. When used in
this way, acid neutralizer prevents the ooze creature from dealing acid damage (assuming it is
normally able to do so) for 1 round.

::: statblock
Spontaneous Alchemy Recipe: [(20 brimstone + 10 salt + 5 urea)/calcination](ref/rule/spontaneous-alchemy)
Craft DC: 15
Time: 10 minutes
Tools: [crucible](ref/eq-misc/crucible)
Type: alchemical weapon
:::
