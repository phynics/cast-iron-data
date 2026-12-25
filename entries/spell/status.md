+++
id = "ref/spell/status"
kind = "spell"
title = "Status"
aon = "SpellDisplay.aspx?ItemName=Status"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "status", path = "json/spells9.json" },
]
[[sources]]
publication = "core-rulebook"
page = "349"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Cleric", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Targets", value = "one living creature touched per three levels" },
]
duration = "1 hour/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Monitors condition, position of allies.", publication = "core-rulebook", page = "227" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Cleric, Medium, Occultist, Oracle, Psychic, Spiritualist, Warpriest, Witch
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 hour/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Targets: one living creature touched per three levels
:::

When you need to keep track of comrades who may get separated, status allows you to mentally monitor
their relative positions and general condition. You are aware of direction and distance to the
creatures and any conditions affecting them: unharmed, wounded, disabled, staggered, unconscious,
dying, nauseated, panicked, stunned, poisoned, diseased, confused, or the like. Once the spell has
been cast upon the subjects, the distance between them and the caster does not affect the spell as
long as they are on the same plane of existence. If a subject leaves the plane, or if it dies, the
spell ceases to function for it.
