+++
id = "ref/spell/elemental-swarm"
kind = "spell"
title = "Elemental Swarm"
aon = "SpellDisplay.aspx?ItemName=Elemental%20Swarm"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "elemental_swarm", path = "json/spells4.json" },
]
[[sources]]
publication = "core-rulebook"
page = "277"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Druid", level = 9 },
  { class = "Shaman", level = 9 },
  { class = "Witch", level = 9 },
]
casting_time = "10 minutes"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "two or more summoned creatures, no two of which can be more than 30 ft. apart" },
]
duration = "10 minutes/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Summons multiple elementals.", publication = "core-rulebook", page = "231" }
+++

::: statblock
title = "Spell statistics"
School: conjuration \[see text\]
Level: 9: Druid, Shaman, Witch
Casting time: 10 minutes
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 10 minutes/level (D)
Saving throw: none
Spell resistance: no
Effect: two or more summoned creatures, no two of which can be more than 30 ft. apart
Subschool: summoning
:::

This spell opens a portal to an Elemental Plane and summons elementals from it. A druid can choose
any plane (Air, Earth, Fire, or Water); a cleric opens a portal to the plane matching his domain.

When the spell is complete, 2d4 Large elementals appear. Ten minutes later, 1d4 Huge elementals
appear. Ten minutes after that, one greater elemental appears. Each elemental has maximum hit points
per HD. Once these creatures appear, they serve you for the duration of the spell.

The elementals obey you explicitly and never attack you, even if someone else manages to gain
control over them. You do not need to concentrate to maintain control over the elementals. You can
dismiss them singly or in groups at any time.

When you use a summoning spell to summon an air, earth, fire, or water creature, it is a spell of
that type.
