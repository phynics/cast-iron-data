+++
id = "ref/magic-wondrous/trapped-beverage"
kind = "item"
title = "Trapped Beverage"
source_ids = ["kobolds-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "trapped_beverage", path = "json/magic_wondrous_slotless06.json" },
]
access = [
  { who = "ref/race/kobold", strength = "common" },
]
[[sources]]
publication = "kobolds-of-golarion"
page = "31"

[fields]
kind = "item"
category = "Wondrous Items"
price = "300 gp"
weight = "2 lbs."
slot = "none"
aura = "faint conjuration"
caster_level = "3rd"
+++

::: statblock
Aura: faint conjuration
CL: 3rd
Slot: none
Price: 300 gp
Weight: 2 lbs.
:::

This brightly labeled bottle or waterskin could appear to contain any number of different beverages,
from absinthe to wine. However, it's actually a magical trap, and when the bottle is opened, a
[spider swarm](ref/monster/spider-spider-swarm) pours out. The swarm stays in the area for 3 rounds,
then disappears. Detecting that the bottle is trapped requires a successful DC 25 Perception check
made by a character with the [trapfinding](ref/ability/trapfinding) ability, and disabling it
requires a successful DC 25 [Disable Device](ref/skill/disable-device) check. After being triggered,
the trapped beverage remains a mundane bottle or wineskin.

### Construction

::: statblock
Requirements: [Craft Wondrous Item](ref/feat/craft-wondrous-item), [summon swarm](ref/spell/summon-swarm)
Cost: 150 gp
:::
