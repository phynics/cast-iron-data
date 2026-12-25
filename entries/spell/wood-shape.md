+++
id = "ref/spell/wood-shape"
kind = "spell"
title = "Wood Shape"
aon = "SpellDisplay.aspx?ItemName=wood%20shape"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wood_shape", path = "json/spells16.json" },
]
[[sources]]
publication = "core-rulebook"
page = "370"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Shaman", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "one touched piece of wood no larger than 10 cu. ft. + 1 cu. ft./level" },
]
duration = "instantaneous"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Reshapes wooden objects to suit you.", publication = "core-rulebook", page = "229" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Druid, Hunter, Occultist, Shaman
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: instantaneous
Saving throw: Will negates (object)
Spell resistance: yes (object)
Target: one touched piece of wood no larger than 10 cu. ft. + 1 cu. ft./level
:::

Wood shape enables you to form one existing piece of wood into any shape that suits your purpose.
While it is possible to make crude coffers, doors, and so forth, fine detail isn't possible. There
is a 30% chance that any shape that includes moving parts simply doesn't work.
