+++
id = "ref/eq-weapon/arrow-bleeding"
kind = "item"
title = "Arrow (bleeding)"
source_ids = ["alchemy-manual", "elves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "arrow_bleeding", path = "json/equipment_weapons.json" },
]
access = [
  { who = "ref/race/elf", strength = "common" },
  { name = "Kyonin", strength = "common" },
]
[[sources]]
publication = "alchemy-manual"
page = "20"
[[sources]]
publication = "elves-of-golarion"
page = "22"

[fields]
kind = "item"
category = "Weapons"
price = "160 gp"
weight = "0.15 lbs."
+++

::: statblock
Price: 160 gp
Weight: 0.15 lbs.
Category: Alchemical Weapons
:::

This sharpened hollow tube looks like the narrow proboscis of some giant insect, but it actually
comes from a carnivorous plant. A bleeding arrow deals normal damage when it hits a creature and
deals 1 point of [bleed](ref/rule/bleed) damage. A critical hit does not multiply the bleed damage.

::: statblock
Spontaneous Alchemy Recipe: [(30 darkwood + 90 myrrh + 25 realgar)/exposure](ref/rule/spontaneous-alchemy)
Craft DC: 25
Time: 1 hour
Tools: -
Type: alchemical weapon
:::

**Note:** Weight is based on 20 normal arrows weighing three pounds. The source material lists
weight as —.
