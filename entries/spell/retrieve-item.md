+++
id = "ref/spell/retrieve-item"
kind = "spell"
title = "Retrieve Item"
aon = "SpellDisplay.aspx?ItemName=Retrieve%20Item"
source_ids = ["classic-treasures-revisited"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "retrieve_item", path = "json/spells8.json" },
]
[[sources]]
publication = "classic-treasures-revisited"
page = "27"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["calling"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 full-round action"
components = "V, S"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Target", value = "an unattended object weighing 1 lb. or less whose longest dimension is 6 inches or less" },
]
duration = "permanent until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Call a marked small item to your hand, once. Fails if another creature holds it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Bard, Skald, Sorcerer, Wizard
Casting time: 1 full-round action
Components: V, S
Range: long (400 ft. + 40 ft./level)
Duration: permanent until discharged
Saving throw: none
Spell resistance: no
Target: an unattended object weighing 1 lb. or less whose longest dimension is 6 inches or less
Subschool: calling
:::

You call a specific nonliving item directly to your hand from a nearby location. First, you must
cast the spell on the item while holding it. Thereafter, you can summon the item by speaking a
special word (set by you when the spell is cast) and snapping your fingers. The item appears
instantly in your hand.

If the item is in the possession of another creature, the spell fails.
