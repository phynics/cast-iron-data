+++
id = "ref/spell/abstemiousness"
kind = "spell"
title = "Abstemiousness"
aon = "SpellDisplay.aspx?ItemName=Abstemiousness"
source_ids = ["inner-sea-gods", "faiths-of-balance"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "abstemiousness", path = "json/spells.json" },
]
access = [
  { who = "ref/faith/irori", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "228"
[[sources]]
publication = "faiths-of-balance"
page = "29"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V"
range = "touch"
effects = [
  { label = "Target", value = "a handful of berries, grains, nuts, or rice" },
]
duration = "1 hour"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "A handful of food lasts a Medium creature a day. It creates no food of its own.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bard, Cleric, Druid, Hunter, Oracle, Skald, Warpriest, Witch
Casting time: 1 standard action
Components: V
Range: touch
Duration: 1 hour
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: a handful of berries, grains, nuts, or rice
:::

Sometimes Irori smiles on his worshipers, granting them a reprieve from physical hunger. This spell
magically enhances a handful of simple food, imbuing it with enough nutrition to satisfy a Medium or
smaller creature for a full day. The spell does not create food, and thus will not alone prevent
someone from starving, but it can extend even limited reserves for lengthy periods.

> _This spell is associated with [Irori](ref/faith/irori)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
