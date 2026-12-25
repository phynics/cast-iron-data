+++
id = "ref/spell/waft"
kind = "spell"
title = "Waft"
aon = "SpellDisplay.aspx?ItemName=Waft"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "waft", path = "json/spells11.json" },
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
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Magus", level = 5 },
  { class = "Occultist", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Shaman", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Spiritualist", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (a dandelion seed)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "up to one creature per 2 levels, no two of which can be more than 30 ft. apart" },
]
duration = "1 hour/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Creatures become light enough to ride the wind. Non-fliers take attack penalties.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Arcanist, Cleric, Druid, Hunter, Magus, Occultist, Oracle, Shaman, Sorcerer, Spiritualist, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M (a dandelion seed)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level
Saving throw: Will negates
Spell resistance: yes
Targets: up to one creature per 2 levels, no two of which can be more than 30 ft. apart
:::

> _[Gathlains](ref/race/gathlain) have access to the following spell._

You make the targets light enough to be carried by wind. Creatures affected by this spell suffer
cumulative penalties for attacking as if under the effects of levitate unless they have a fly speed.
Treat each target as two size categories lighter for the purposes of being checked or blown away by
wind. If a target has a fly speed, it can fly overland at the wind's speed in the same direction as
the wind by succeeding at a DC 20 Fly check. If a creature flying overland this way attempts to
change direction, it risks being blown away as usual. By linking hands or creating a connection with
rope, creatures affected by this spell can be towed through the air by a flying creature as if each
weighed only one-eighth its actual weight.
