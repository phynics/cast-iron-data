+++
id = "ref/spell/quintessence-mastery"
kind = "spell"
title = "Quintessence Mastery"
aon = "SpellDisplay.aspx?ItemName=Quintessence%20Mastery"
source_ids = ["planar-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "quintessence_mastery", path = "json/spells8.json" },
]
[[sources]]
publication = "planar-adventures"
page = "43"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Cleric", level = 8 },
  { class = "Oracle", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Witch", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 round or 4 hours; see text"
components = "V, S, F (a staff crafted from the chosen plane's material worth 2,500 gp)"
range = "personal or up to 10 10-ft. cubes/level (S)"
effects = [
  { label = "Effect", value = "control over a plane's terrain and traits" },
]
duration = "1 hour/level or 1 day/level; see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Exercise limited control over the quintessence of an Outer Plane, creating or shaping terrain.", publication = "planar-adventures", page = "35" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 8: Arcanist, Cleric, Oracle, Sorcerer, Witch, Wizard
Casting time: 1 round or 4 hours; see text
Components: V, S, F (a staff crafted from the chosen plane's material worth 2,500 gp)
Range: personal or up to 10 10-ft. cubes/level (S)
Duration: 1 hour/level or 1 day/level; see text
Saving throw: none
Spell resistance: no
Effect: control over a plane's terrain and traits
:::

This spell grants the caster limited control over the quintessence of an Outer Plane. The control
granted by quintessence mastery can take one of two forms, depending on the version of the spell
cast. Both versions can be cast only on one of the nine Outer Planes, for it is these planes, not
the Transitive or Inner Planes, that are comprised of quintessence.

_Planewarp:_ This allows the caster to create various objects or effects. When this spell is cast,
you can replicate a number of effects from one or more of the following spells: control water,
diminish plants, fog cloud, major creation, move earth, plant growth, secure shelter, soften earth
and stone, spike growth, spike stones, stone shape, transmute mud to rock, transmute rock to mud,
wall of stone, or wall of thorns. The total spell levels of effects to be created must not exceed 8.
For example, you could use this spell to replicate the effects of fog cloud, secure shelter, and
soften earth and stone (since these three spells have levels that add up to 8) or diminish plants
and spike stones (since these two spells have levels that add up to 7), but not move earth and plant
growth (since these two spells have levels that add up to 9). If a spell appears on different spell
lists at different levels, use the lowest level-control water, for example, counts as a 4th-level
spell even though it's a 6th-level spell for sorcerers and wizards. This list need not be
exhaustive; at the GM's discretion, this list may be expanded to include similar spells from other
sources or similarly themed effects that do not mimic specific spells. This version of the spell has
a casting time of 1 round and lasts for 1 hour per caster level or until its effects are expended.

_Shape Realm:_ This functions similarly to [create demiplane](ref/spell/create-demiplane), except
that it alters an equivalent area of the plane the caster is on rather than creating a
self-contained realm on the Astral or Ethereal Plane. You cannot grant the affected area an
alignment or essence trait opposed by the plane's traits (such as granting the lawful-aligned trait
to a portion of Elysium), and the area is not self-contained. At the GM's discretion, additional
restrictions beyond those listed in the create demiplane spell may limit this spell's effects, and
additional options for customizing the affected area may be available. This version of the spell has
a casting time of 4 hours and lasts for 1 day per caster level. This version of quintessence mastery
can be made [permanent](ref/spell/permanency) in the same way and for the same cost as create
demiplane. This version of quintessence mastery does not function within the boundaries of a divine
realm.
