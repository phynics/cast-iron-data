+++
id = "ref/spell/winged-sword"
kind = "spell"
title = "Winged Sword"
aon = "SpellDisplay.aspx?ItemName=Winged%20Sword"
source_ids = ["arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "winged_sword", path = "json/spells16.json" },
]
[[sources]]
publication = "arcane-anthology"
page = "10"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Inquisitor", level = 3 },
  { class = "Magus", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one melee weapon" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless) (object)"
spell_resistance = "yes (harmless) (object)"
summary = { text = "Melee weapon gains the throwing special ability. Lasts 10 minutes per level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Bloodrager, Magus, Occultist, Paladin, Sorcerer, Wizard\
3: Inquisitor
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: Will negates (harmless) (object)
Spell resistance: yes (harmless) (object)
Target: one melee weapon
:::

The weapon targeted by this spell grows small feathered wings. For the duration of the spell, the
weapon acts as if it had the throwing weapon special ability. This spell can be used in place of
magic stone as a prerequisite for the throwing weapon special ability.
