+++
id = "ref/spell/restore-corpse"
kind = "spell"
title = "Restore Corpse"
aon = "SpellDisplay.aspx?ItemName=Restore%20Corpse"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "restore_corpse", path = "json/spells8.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "235"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Medium", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "corpse touched" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Skeletal corpse grows flesh.", publication = "ultimate-magic", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Arcanist, Cleric, Druid, Hunter, Medium, Occultist, Oracle, Psychic, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: corpse touched
:::

You grow flesh on a decomposed or skeletonized corpse of a Medium or smaller creature, providing it
with sufficient flesh that it can be animated as a zombie rather than a skeleton. The corpse looks
as it did when the creature died. The new flesh is somewhat rotted and not fit for eating.
