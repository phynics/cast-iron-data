+++
id = "ref/eq-weapon/arrow-pheromone"
kind = "item"
title = "Arrow (pheromone)"
source_ids = ["alchemy-manual", "elves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "arrow_pheromone", path = "json/equipment_weapons.json" },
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
price = "15 gp"
weight = "0.15 lbs."
+++

::: statblock
Price: 15 gp
Weight: 0.15 lbs.
Category: Alchemical Weapons
:::

The arrowhead of this arrow is coated with potent substances that react to blood and sweat,
releasing a strong aroma that most predators recognize as the scent of tasty injured prey and other
creatures perceive as merely unpleasant. Any creature with the [scent](ref/umr/scent) ability gains
a +2 circumstance bonus on attack and damage rolls against a target marked with a pheromone arrow.
This effect lasts for 1 hour or until the target spends 1 minute washing it off.

::: statblock
Spontaneous Alchemy Recipe: [(10 myrrh + 10 salt + 14 urea)/congelation](ref/rule/spontaneous-alchemy)
Craft DC: 25
Time: 10 minutes
Tools: [alchemist's lab](ref/eq-misc/alchemists-lab)
Type: alchemical weapon
:::

**Note:** Weight is based on 20 normal [arrows](ref/eq-weapon/arrow) weighing three pounds. The
source material lists weight as —.
