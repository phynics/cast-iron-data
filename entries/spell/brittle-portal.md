+++
id = "ref/spell/brittle-portal"
kind = "spell"
title = "Brittle Portal"
aon = "SpellDisplay.aspx?ItemName=Brittle%20Portal"
source_ids = ["inner-sea-gods", "faiths-of-corruption"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "brittle_portal", path = "json/spells2.json" },
]
access = [
  { who = "ref/faith/rovagug", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "230"
[[sources]]
publication = "faiths-of-corruption"
page = "29"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "5-ft.-radius spread" },
]
duration = "1 round/level"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Cut a nonmagical surface's hardness by 2 per level. Affects a 5-ft.-radius spread.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Antipaladin, Arcanist, Cleric, Druid, Hunter, Inquisitor, Oracle, Red Mantis Assassin, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates (object)
Spell resistance: yes (object)
Area: 5-ft.-radius spread
:::

This spell weakens the bonds of existence, and reduces the
[hardness](ref/rule/breaking-things#sec-smashing-an-object) of any nonmagical surface within its
area of effect by 2 per caster level. The spell is centered on a flat surface chosen by the caster,
and the hardness reduction effect persists for the duration of the spell.

> _This spell is associated with [Rovagug](ref/faith/rovagug)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
