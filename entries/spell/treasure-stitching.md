+++
id = "ref/spell/treasure-stitching"
kind = "spell"
title = "Treasure Stitching"
aon = "SpellDisplay.aspx?ItemName=Treasure%20Stitching"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "treasure_stitching", path = "json/spells10.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "250"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 4 },
  { class = "Cleric", level = 5 },
  { class = "Occultist", level = 4 },
  { class = "Oracle", level = 5 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M (a piece of embroidered cloth no larger than 10-ft. square worth 100 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "all objects on cloth" },
]
duration = "1 day/level (D)"
saving_throw = "Fortitude negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Objects on cloth become embroidered.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Bard, Occultist, Skald\
5: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M (a piece of embroidered cloth no larger than 10-ft. square worth 100 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level (D)
Saving throw: Fortitude negates (object)
Spell resistance: yes (object)
Targets: all objects on cloth
:::

You can transform all objects placed on a cloth into an embroidered, two-dimensional representation,
making it easy for you to store and transport the items. You can pile any amount or weight of
objects on the cloth so long as the pile stays within the dimensions of the cloth (up to a 10-foot
cube). When you cast the spell the entire pile disappears into the cloth, replaced by a highly
accurate, sewn picture of the pile from whatever angle you wish. The cloth retains its normal weight
and dimensions. You can restore the pile of objects at any time as a full-round action by unfurling
the cloth and ordering the spell to end, consuming the cloth. Anyone else wishing to restore the
objects must successfully dispel your spell. If the cloth is destroyed or significantly damaged, all
objects held within the cloth are lost. This spell cannot affect artifacts or other sorts of
similarly unique objects.
