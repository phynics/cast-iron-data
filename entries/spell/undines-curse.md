+++
id = "ref/spell/undines-curse"
kind = "spell"
title = "Undine's Curse"
aon = "SpellDisplay.aspx?ItemName=Undine%27s%20Curse"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "undines_curse", path = "json/spells11.json" },
]
access = [
  { who = "ref/race/undine", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "179"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["curse", "evil"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 hour/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target stops breathing if asleep or unable to act. No effect on non-breathers.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Descriptors: curse, evil
:::

> _[Undines](ref/race/undine) have access to the following spell._

The target loses its body's natural ability to breathe automatically. As long as it remains
conscious and is able to take physical actions, it keeps breathing and is able to function normally.
If it is ever unconscious (including sleeping) or unable to take physical actions, it stops
breathing, must hold its breath, and might begin to suffocate. Creatures that do not have to breathe
are immune to this spell.
