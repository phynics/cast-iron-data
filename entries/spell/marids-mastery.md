+++
id = "ref/spell/marids-mastery"
kind = "spell"
title = "Marid's Mastery"
aon = "SpellDisplay.aspx?ItemName=Marid%27s%20Mastery"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "marids_mastery", path = "json/spells6.json" },
]
access = [
  { who = "ref/race/undine", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "178"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["water"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "willing creature touched" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "+1 attack and damage when both touch water. -4 if either touches the ground.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bloodrager, Cleric, Druid, Hunter, Oracle, Ranger, Red Mantis Assassin, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: willing creature touched
Descriptors: water
:::

> _[Undines](ref/race/undine) have access to the following spell._

The target gains a +1 bonus on attack and damage rolls if it and its opponent are touching water. If
the opponent or the target is touching the ground, the target takes a -4 penalty on attack and
damage rolls.
