+++
id = "ref/eq-poison/flaming-doom"
kind = "item"
title = "Flaming doom"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "flaming_doom", path = "json/equipment_poisons.json" },
]
access = [
  { who = "ref/race/orc", strength = "common" },
  { who = "ref/race/half-orc", strength = "common" },
]
[[sources]]
publication = "alchemy-manual"
page = "7"

[fields]
kind = "item"
category = "Poisons"
price = "900 gp"
+++

::: statblock
Price: 900 gp
Weight: —
:::

**Type:** Poison (Injury)

**Save:** Fortitude DC 18

**Frequency:** 1/round for 6 rounds

**Effect:** 1d6 fire damage and victim possibly catches on fire

**Cure:** 2 saves

::: statblock
Spontaneous Alchemy Recipe: [(200 magnesium + 200 phosphorus + 250 saltpeter)/distillation](ref/rule/spontaneous-alchemy)
Craft: DC 18
Time: 1 day
Tools: [retort](ref/eq-misc/retort)
Type: poison
:::
