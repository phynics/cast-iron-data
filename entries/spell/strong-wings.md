+++
id = "ref/spell/strong-wings"
kind = "spell"
title = "Strong Wings"
aon = "SpellDisplay.aspx?ItemName=Strong%20Wings"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "strong_wings", path = "json/spells15.json" },
]
access = [
  { who = "ref/race/strix", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "201"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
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
summary = { text = "Winged flier gets +10 ft. fly speed, better agility. Maneuverability can't pass good.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bloodrager, Druid, Hunter, Ranger, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

> _[Strix](ref/race/strix) have access to the following spell._

The target's wings grow more powerful, causing its fly speed to increase by +10 feet and its
maneuverability to improve by one category (to a maximum of good). This increase counts as an
enhancement bonus. This spell has no effect on wingless creatures or winged creatures that cannot
fly.
