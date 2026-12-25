+++
id = "ref/spell/karmic-blessing"
kind = "spell"
title = "Karmic Blessing"
aon = "SpellDisplay.aspx?ItemName=Karmic%20Blessing"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "karmic_blessing", path = "json/spells6.json" },
]
access = [
  { who = "ref/race/samsaran", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "199"

[fields]
kind = "spell"
school = "divination"
descriptors = ["good"]
levels = [
  { class = "Cleric", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 round/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target treats a chosen skill as a class skill.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Cleric, Oracle, Warpriest, Witch
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 round/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Descriptors: good
:::

> _[Samsarans](ref/race/samsaran) have access to the following spell._

The target treats one skill of your choice as a class skill.
