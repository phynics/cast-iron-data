+++
id = "ref/eq-weapon/arrow-lodestone"
kind = "item"
title = "Arrow (lodestone)"
source_ids = ["alchemy-manual", "elves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "arrow_lodestone", path = "json/equipment_weapons.json" },
]
access = [
  { who = "ref/race/elf", strength = "common" },
  { name = "Kyonin", strength = "common" },
]
[[sources]]
publication = "alchemy-manual"
page = "21"
[[sources]]
publication = "elves-of-golarion"
page = "22"

[fields]
kind = "item"
category = "Weapons"
price = "10 gp"
weight = "0.3 lbs."
+++

::: statblock
Price: 10 gp
Weight: 0.3 lbs.
Category: Alchemical Weapons
:::

This heavy iron arrowhead is sealed with an alchemical resin. Pulling a small string (a move action)
breaks the seal and triggers a reaction in the arrowhead, greatly increasing its magnetic
properties. You gain a +4 circumstance bonus on attack rolls when firing a lodestone arrow at a
target wearing metal armor or a target made of metal, but the magnetized arrow deals only half
damage on a successful hit. The increased magnetism fades 1 round after you activate a lodestone
arrow, after which it becomes a normal arrow.

::: statblock
Spontaneous Alchemy Recipe: [(8 myrrh + 6 salt + 4 silver)/exposure](ref/rule/spontaneous-alchemy)
Craft DC: 25
Time: 1 hour
Tools: -
Type: alchemical weapon
:::

**Note:** Weight is based on 20 normal [arrows](ref/eq-weapon/arrow) weighing three pounds and
assuming these "heavy iron" arrows weight double that. The source material lists weight as —.
