+++
id = "ref/spell/widen-auras"
kind = "spell"
title = "Widen Auras"
aon = "SpellDisplay.aspx?ItemName=Widen%20Auras"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "widen_auras", path = "json/spells16.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "199"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Paladin", level = 2 },
]
casting_time = "1 standard action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Increase the range of auras bestowed by your class.", publication = "advanced-class-guide", page = "163" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Antipaladin, Paladin
Casting time: 1 standard action
Components: V
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
:::

The range of your antipaladin or paladin auras doubles. For example, if you're a paladin, your aura
of courage affects allies within 20 feet instead of within 10 feet.
