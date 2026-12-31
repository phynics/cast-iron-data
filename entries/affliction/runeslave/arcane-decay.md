+++
id = "ref/affliction/runeslave/arcane-decay"
kind = "affliction"
title = "Arcane Decay"
source_ids = ["rise-of-the-runelords-anniversary-edition"]
parent = "ref/template/runeslave"
tags = ["disease"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "runeslave|affliction:arcane-decay", path = "json/monster_template4.json" },
]
[[sources]]
publication = "rise-of-the-runelords-anniversary-edition"
page = "412"

[fields]
kind = "none"
+++

::: statblock
Type: Disease (Inherited-non-contagious)
Save: Fortitude DC 15
Frequency: 1/week
Effect: Gain one runescar
Cure: none (but see above)
:::

Only [limited wish](ref/spell/limited-wish), [miracle](ref/spell/miracle), or [wish](ref/spell/wish) can prevent or cure arcane decay, but doing so removes the entire template, reverting the runeslave back to the base creature. Multiple successful Fortitude saves only delay the decay and do not cure the creature of the disease.

When a runeslave's number of runescars equals its Hit Dice, it dies.
