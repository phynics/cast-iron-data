+++
id = "ref/eq-poison/fury-gas"
kind = "item"
title = "Fury gas"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fury_gas", path = "json/equipment_poisons.json" },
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
weight = "1/2 lb."
+++

::: statblock
Price: 900 gp
Weight: 1/2 lb.
:::

**Type:** Poison (Inhaled)

**Save:** Fortitude DC 16

**Frequency:** 1/minute for 4 minutes

**Effect:** Non-orcs are blinded for 1 minute. Orcs rage for 1 minute, gaining a +2 alchemical bonus
to Strength and Dexterity, a +1 alchemical bonus on Will saves, and a -2 penalty to AC. This
poison's effects are otherwise similar to a barbarian's rage, except that affected orcs are unable
to discern friend from foe - attacking the nearest creature each round - and they are not fatigued
afterward

**Cure:** 2 saves

::: statblock
Spontaneous Alchemy Recipe: [(180 brimstone + 80 quicksilver + 60 saltpeter)/fermentation](ref/rule/spontaneous-alchemy)
Craft: DC 16
Time: 1 day
Tools: heat source
Type: poison
:::
