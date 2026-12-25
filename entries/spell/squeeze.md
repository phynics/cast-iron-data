+++
id = "ref/spell/squeeze"
kind = "spell"
title = "Squeeze"
aon = "SpellDisplay.aspx?ItemName=Squeeze"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "squeeze", path = "json/spells9.json" },
]
access = [
  { who = "ref/race/vishkanya", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "209"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target slips through tight spaces more easily. Fits spaces a quarter its width.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Arcanist, Investigator, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Subschool: polymorph
:::

> _[Vishkanyas](ref/race/vishkanya) have access to the following spell._

The target becomes flexible regardless of its actual size and mass. It can move through areas at
least half its size with no penalty for squeezing. It can move through a space at least one-quarter
its width using the penalties for squeezing through a space at least half its width.
