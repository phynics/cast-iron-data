+++
id = "ref/spell/flexible-fury"
kind = "spell"
title = "Flexible Fury"
aon = "SpellDisplay.aspx?ItemName=Flexible%20Fury"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "flexible_fury", path = "json/spells4.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "182"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bard", level = 3 },
  { class = "Skald", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Swap one rage power for another.", publication = "advanced-class-guide", page = "163" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Bard, Skald
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

You swap one of your current rage powers for another rage power you qualify for. If the rage power
granted by this spell has a use limitation (such as once per rage or a number of times per day), any
uses of that rage power count toward that limit (including for later castings of this spell).

If you swap out a rage power that is required to qualify for another one of your rage powers, you
cannot use any rage powers dependent on the one you swapped out until the spell ends. For example,
if you have the intimidating glare and terrifying howl rage powers and you swap out intimidating
glare for surprise accuracy, you cannot use terrifying howl until the spell ends.
