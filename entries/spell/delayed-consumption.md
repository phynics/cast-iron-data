+++
id = "ref/spell/delayed-consumption"
kind = "spell"
title = "Delayed Consumption"
aon = "SpellDisplay.aspx?ItemName=Delayed%20Consumption"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "delayed_consumption", path = "json/spells3.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "215"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 5 },
  { class = "Investigator", level = 5 },
]
casting_time = "1 standard action"
components = "S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 day/level (d) or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Extract doesn't come into effect until you want it to.", publication = "advanced-players-guide", page = "190" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Alchemist, Investigator
Casting time: 1 standard action
Components: S
Range: personal
Duration: 1 day/level (d) or until discharged
Saving throw: none
Spell resistance: no
Target: you
:::

When you consume this extract, you quickly consume another extract of your choice-this second
extract's effects do not come into effect until a later point. You must consume this second,
companion extract on the round following delayed consumption or waste the extract. The companion
extract can be no higher than 4th level, and you must pay any costs associated with the companion
extract when you consume it.

At any point during the duration of this extract, you can cause the companion extract to take effect
as an immediate action. You can only have one delayed consumption in effect at one time. If a second
is consumed, the first is dispelled without any effect.
