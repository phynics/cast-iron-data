+++
id = "ref/spell/sky-swim"
kind = "spell"
title = "Sky Swim"
aon = "SpellDisplay.aspx?ItemName=Sky%20Swim"
source_ids = ["inner-sea-gods", "faiths-of-balance"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sky_swim", path = "json/spells9.json" },
]
access = [
  { who = "ref/faith/gozreh", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "241"
[[sources]]
publication = "faiths-of-balance"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["air"]
levels = [
  { class = "Bloodrager", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "Large or smaller creature touched" },
]
duration = "1 minute/level"
saving_throw = "none (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target swims through the air using Swim checks. Cannot swim through very high winds.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Bloodrager, Cleric, Druid, Hunter, Oracle, Shaman, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 minute/level
Saving throw: none (harmless)
Spell resistance: yes (harmless)
Target: Large or smaller creature touched
Descriptors: air
:::

This spell grants the target the ability to swim through the air. If the target has a swim speed, it
can move through the air at that speed. Otherwise, it must succeed at Swim checks to move as normal.
Still air is treated as calm water, light or moderate wind is treated as rough water, strong or
severe wind is treated as stormy water, and the target cannot swim through stronger winds. This
spell does not grant the ability to breathe air to creatures that normally can't.

> _This spell is associated with [Gozreh](ref/faith/gozreh)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
