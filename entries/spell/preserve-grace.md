+++
id = "ref/spell/preserve-grace"
kind = "spell"
title = "Preserve Grace"
aon = "SpellDisplay.aspx?ItemName=Preserve%20Grace"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "preserve_grace", path = "json/spells14.json" },
]
access = [
  { who = "ref/rule/aff-lights", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "115"

[fields]
kind = "spell"
school = "divination"
descriptors = ["good"]
levels = [
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 minute"
components = "V, S, F (a silver hand mirror worth 50 gp)"
range = "touch"
effects = [
  { label = "Target", value = "one good-aligned creature" },
]
duration = "1 day"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Target foresees the moral results of its choices. Guidance favors mercy and peace.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Inquisitor, Paladin\
2: Cleric, Oracle, Warpriest
Casting time: 1 minute
Components: V, S, F (a silver hand mirror worth 50 gp)
Range: touch
Duration: 1 day
Saving throw: Will negates (harmless)
Spell resistance: no
Target: one good-aligned creature
Descriptors: good
:::

The [Lantern Bearers](ref/rule/aff-lights) must often make difficult decisions during their
missions, such as determining what to do with captured enemies-should they be executed, imprisoned,
set free, or given a chance to mend their ways? With this spell, you grant a creature the ability to
foresee moral consequences, as if the creature were wearing a phylactery of faithfulness. The
spell's guidance focuses on the protection of beauty and encourages peaceful resolution and mercy.
