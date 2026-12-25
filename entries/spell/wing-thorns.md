+++
id = "ref/spell/wing-thorns"
kind = "spell"
title = "Wing Thorns"
aon = "SpellDisplay.aspx?ItemName=Wing%20Thorns"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wing_thorns", path = "json/spells16.json" },
]
access = [
  { who = "ref/race/gathlain", strength = "typical" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "14"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["poison"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Antipaladin", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 4 },
  { class = "Shaman", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Wings grow thorns that strike and can sicken. The thorns work as armor spikes.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Antipaladin, Bloodrager, Druid, Hunter, Investigator, Shaman, Witch\
4: Magus
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
Descriptors: poison
:::

> _[Gathlains](ref/race/gathlain) have access to the following spell._

Your wings sprout poisonous thorns each the size of a dagger. You can use these thorns like armor
spikes. In addition, you can make two wing attacks as primary natural weapons. If you are Small, the
wings deal 1d3 points of bludgeoning and piercing damage plus your Strength modifier (unless you
also attack with a weapon, in which case they are treated as a secondary natural weapon). A creature
damaged by your wing thorns experiences intense itching, gaining the sickened condition while the
spell lasts unless it succeeds at a Fortitude saving throw.
