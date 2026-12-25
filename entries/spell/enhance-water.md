+++
id = "ref/spell/enhance-water"
kind = "spell"
title = "Enhance Water"
aon = "SpellDisplay.aspx?ItemName=Enhance%20Water"
source_ids = ["inner-sea-gods", "faiths-of-purity"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "enhance_water", path = "json/spells4.json" },
]
access = [
  { who = "ref/faith/cayden-cailean", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "233"
[[sources]]
publication = "faiths-of-purity"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 round"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "1 pint of water/level" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates (harmless, object)"
spell_resistance = "yes (harmless, object)"
summary = { text = "Turn water into ale or wine, purging its toxins. Affects 1 pint per level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bard, Cleric, Oracle, Paladin, Skald, Warpriest
Casting time: 1 round
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: Fortitude negates (harmless, object)
Spell resistance: yes (harmless, object)
Target: 1 pint of water/level
:::

This spell transforms water into an alcoholic beverage, typically ale, beer, mead, or wine. The
alcohol is of middling quality but perfectly drinkable. The spell also serves to remove poisons,
diseases, minerals, and other toxins from the water as it transforms. The more contaminants that
exist in the water, the darker the ale or the more full-bodied the wine becomes. The beverage's
alcohol content is not affected by the presence or absence of contaminants.

This spell does not work on unholy water, potions, or other liquids with magical power.

> _This spell is associated with [Cayden Cailean](ref/faith/cayden-cailean)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
