+++
id = "ref/spell/ironbeard"
kind = "spell"
title = "Ironbeard"
aon = "SpellDisplay.aspx?ItemName=Ironbeard"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ironbeard", path = "json/spells6.json" },
]
access = [
  { who = "ref/race/dwarf", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "19"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "willing creature touched" },
]
duration = "1 minute/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Beard grants +1 armor AC and acts as armor spikes. Verbal spells have 20% failure.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Antipaladin, Cleric, Hunter, Magus, Oracle, Paladin, Ranger, Warpriest
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: willing creature touched
:::

> _[Dwarven](ref/race/dwarf) spellcasters are renowned for shaping the ground beneath them, molding
> metal, and using magic to aid their craft. This spell is one of several samples of such magics._

This spell causes a brushy beard of stiff iron to erupt from the face of a willing target. The
ironbeard grants a +1 armor bonus to AC, and this bonus stacks with any armor worn by the creature.
The ironbeard may also be used as a weapon equivalent to cold iron armor spikes. The ironbeard makes
it difficult to speak, so any spellcasting with a verbal component has a 20% spell failure chance.
