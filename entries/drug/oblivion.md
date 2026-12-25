+++
id = "ref/drug/oblivion"
kind = "affliction"
title = "Oblivion"
source_ids = ["potions-and-poisons"]
tags = ["addiction"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "oblivion", path = "json/drugs.json" },
]
access = [
  { name = "Cassomir", strength = "common" },
  { name = "Absalom", strength = "common" },
]
[[sources]]
publication = "potions-and-poisons"
page = "27"

[fields]
kind = "none"
+++

::: statblock
Type: ingested
Addiction: severe
Fortitude DC: 26
Price: 100 gp
Effect: a user under the effect of a [suggestion](ref/spell/suggestion) spell can attempt another saving throw (with the effect's original DC) to shake off the spell's effect, but he loses all memories from the previous 1d4 hours, as per [modify memory](ref/spell/modify-memory) but without the 5-minute limit
Damage: 1d4 damage to a random ability score
:::

A less pure version of refined [cytillesh](ref/eq-poison/cytillesh-extract), oblivion retains the
unpredictable side effects and highly addictive properties of the source material. Oblivion is
common in Cassomir's slums and the Puddles district of Absalom.
