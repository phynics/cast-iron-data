+++
id = "ref/spell/winter-feathers"
kind = "spell"
title = "Winter Feathers"
aon = "SpellDisplay.aspx?ItemName=Winter%20Feathers"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "winter_feathers", path = "json/spells16.json" },
]
access = [
  { who = "ref/race/tengu", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "167"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "feathered creature touched" },
]
duration = "24 hours"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Feathers ward off cold weather down to -50° F. Not against cold damage or ice.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Arcanist, Bloodrager, Cleric, Druid, Hunter, Inquisitor, Oracle, Ranger, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 24 hours
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: feathered creature touched
:::

> _[Tengus](ref/race/tengu) have access to the following spell._

The target's feathers thicken and fluff up to ward against winter's chill. The target suffers no
harm from being in a cold environment, and can exist comfortably in conditions as low as -50 degrees
Fahrenheit without having to make Fortitude saves. The creature's equipment is likewise protected.
This spell doesn't provide any protection from cold damage, nor does it protect against other
environmental hazards associated with cold weather (such as slipping on ice, blindness from snow,
and so on).

When you cast this spell, you may have the target's feathers turn white for the duration, granting
it a +4 circumstance bonus on Stealth checks to hide in ice and snow.
