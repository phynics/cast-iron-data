+++
id = "ref/spell/zone-of-foul-flames"
kind = "spell"
title = "Zone of Foul Flames"
aon = "SpellDisplay.aspx?ItemName=Zone%20of%20Foul%20Flames"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "zone_of_foul_flames", path = "json/spells16.json" },
]
access = [
  { name = "Nidal", strength = "common" },
  { who = "ref/faith/zon-kuthon", strength = "common" },
]
[[sources]]
publication = "inner-sea-magic"
page = "63"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a sliver of tree bark from a burnt tree from the Uskwood)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "20-ft.-radius spread" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Zone where magic fire also burns its own user. +4 saves vs. fire, but not vs. one's own magic.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Druid, Hunter
Casting time: 1 standard action
Components: V, S, M (a sliver of tree bark from a burnt tree from the Uskwood)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Area: 20-ft.-radius spread
:::

The twisted druids of the Uskwood forsook fire in ages past for the glory of Zon-Kuthon. Despite
this aversion, these servants of Nidal know well the sting of flame, and have learned to turn it
back on those that wield it. This spell creates a zone where magical fire effects twist and lash out
against those who create the effects. A zone of foul flames looks unremarkable to the casual
observer, but a Perception check (DC = 20 + the caster's level) reveals a faint rippling effect in
the area, as if of heat distortions in the air.

Whenever a creature casts a spell with the fire descriptor or activates a magical fire effect (as
from a magic item or a special attack) while that creature is located in a zone of foul flames, that
creature takes full fire damage from the effect. If the effect allows a saving throw to reduce the
damage, the victim may attempt the same saving throw to reduce the damage. All creatures in a zone
of foul flames gain a +4 circumstance bonus on all saving throws against fire effects, except for
those made by a creature attempting to save against fire damage from his own magic. Nonmagical fire
in a zone of foul flames burns half as brightly but is otherwise not affected.
