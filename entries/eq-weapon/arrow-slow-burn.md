+++
id = "ref/eq-weapon/arrow-slow-burn"
kind = "item"
title = "Arrow (slow burn)"
source_ids = ["alchemy-manual", "elves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "arrow_slow_burn", path = "json/equipment_weapons.json" },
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
page = "23"

[fields]
kind = "item"
category = "Weapons"
price = "100 gp"
weight = "0.15 lbs."
+++

::: statblock
Price: 100 gp
Weight: 0.15 lbs.
Category: Alchemical Weapons
:::

Behind the head of this arrow is a small receptacle of alchemical material that heats up when
exposed to air and eventually combusts; barbs on the arrowhead pierce the pouch when it hits a
target. If you hit a target with a slow burn arrow, it deals damage as normal, but at the beginning
of your next turn, the arrow bursts into flames and deals 1d6 points of fire damage to the target.

::: statblock
Spontaneous Alchemy Recipe: [(70 magnesium + 80 myrrh + 25 phosphorus)/congelation](ref/rule/spontaneous-alchemy)
Craft DC: 25
Time: 10 minutes
Tools: [alchemist's lab](ref/eq-misc/alchemists-lab)
Type: alchemical weapon
:::

**Note:** Weight is based on 20 normal [arrows](ref/eq-weapon/arrow) weighing three pounds. The
source material lists weight as —.
