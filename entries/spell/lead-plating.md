+++
id = "ref/spell/lead-plating"
kind = "spell"
title = "Lead Plating"
aon = "SpellDisplay.aspx?ItemName=Lead%20Plating"
source_ids = ["kobolds-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lead_plating", path = "json/spells6.json" },
]
access = [
  { who = "ref/race/kobold", strength = "common" },
]
[[sources]]
publication = "kobolds-of-golarion"
page = "27"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Investigator", level = 3 },
  { class = "Oracle", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, F (an ounce of lead)"
range = "touch"
effects = [
  { label = "Target", value = "a creature or object weighing up to 100 lbs./level" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates (harmless) (object)"
spell_resistance = "yes (harmless) (object)"
summary = { text = "Lead sheath blocks radiation and many divinations. Does not coat carried equipment.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Cleric, Druid, Hunter, Oracle, Ranger, Sorcerer, Warpriest, Witch, Wizard\
3: Alchemist, Investigator
Casting time: 1 standard action
Components: V, S, F (an ounce of lead)
Range: touch
Duration: 1 minute/level (D)
Saving throw: Will negates (harmless) (object)
Spell resistance: yes (harmless) (object)
Target: a creature or object weighing up to 100 lbs./level
Subschool: creation
:::

You enclose the target in a thin sheath of lead. This doesn't restrict the target's movement or
functionality, but protects it from the effects of radiation and prevents the penetration of many
divination spells. The lead doesn't coat the target's equipment.
