+++
id = "ref/eq-poison/smell-of-fear"
kind = "item"
title = "Smell of fear"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "smell_of_fear", path = "json/equipment_poisons.json" },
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
price = "600 gp"
weight = "1/2 lb."
+++

::: statblock
Price: 600 gp
Weight: 1/2 lb.
:::

**Type:** Poison (Inhaled)

**Save:** Fortitude DC 17

**Frequency:** 1/minute for 6 minutes

**Effect:** Wisdom damage 1d2 and if the victim would become shaken during the next 1 minute, she
becomes frightened instead

**Cure:** 2 saves

::: statblock
Spontaneous Alchemy Recipe: [(170 quicksilver + 170 realgar)/fermentation](ref/rule/spontaneous-alchemy)
Craft: DC 17
Time: 1 day
Tools: heat source
Type: poison
:::
