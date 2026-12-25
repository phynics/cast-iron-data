+++
id = "ref/eq-misc/bloodgorge"
kind = "item"
title = "Bloodgorge"
source_ids = ["alchemy-manual"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bloodgorge", path = "json/equipment_misc.json" },
]
access = [
  { who = "ref/race/orc", strength = "common" },
  { who = "ref/race/half-orc", strength = "common" },
]
[[sources]]
publication = "alchemy-manual"
page = "6"

[fields]
kind = "item"
category = "Miscellaneous Equipment"
price = "40 gp"
weight = "1/2 lb."
+++

::: statblock
Price: 40 gp
Weight: 1/2 lb.
Category: Alchemical Remedies
:::

When you imbibe this syrupy black serum, your blood thins dramatically and gushes forth from even
minor wounds. Anytime you take [bleed](ref/rule/bleed) damage, any creatures adjacent to you must
succeed at a Fortitude save (DC 10 + the amount of bleed damage taken) or be
[nauseated](ref/misc/nauseated) for 1 round. A dose of bloodgorge lasts for 1 hour.

::: statblock
Spontaneous Alchemy Recipe: [(5 cold iron + 10 dew of lunary)/filtration](ref/rule/spontaneous-alchemy)
Craft DC: 25
Time: 10 minutes
Tools: [filter](ref/eq-misc/filter)
Type: alchemical remedy
:::
