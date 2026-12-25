+++
id = "ref/eq-weapon/lyddric-essence"
kind = "item"
title = "Lyddric essence"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lyddric_essence", path = "json/equipment_weapons.json" },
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
category = "Weapons"
price = "20 gp"
weight = "1 lb."
+++

::: statblock
Price: 20 gp
Weight: 1 lb.
Category: Alchemical Weapons
:::

This enzyme is derived from a parasitic fungus that breaks down most organic tissue, and is
especially destructive to plants and other fungi. A flask of lyddric essence can be used like a
flask of [acid](ref/eq-weapon/acid), dealing normal acid damage to creatures not of the plant type.
However, plant creatures, plants, and fungi targeted with lyddric essence take 2d6 points of acid
damage on a direct hit, or 2 points of acid splash damage if within 5 feet of where it hits.

::: statblock
Spontaneous Alchemy Recipe: [(15 brimstone + 3 cytillesh spores)/distillation](ref/rule/spontaneous-alchemy)
Craft DC: 20
Time: 1 day
Tools: [retort](ref/eq-misc/retort)
Type: alchemical weapon
:::
