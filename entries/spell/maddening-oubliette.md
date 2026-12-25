+++
id = "ref/spell/maddening-oubliette"
kind = "spell"
title = "Maddening Oubliette"
aon = "SpellDisplay.aspx?ItemName=Maddening%20Oubliette"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "maddening_oubliette", path = "json/spells6.json" },
]
access = [
  { who = "ref/faith/zon-kuthon", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "237"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["teleportation"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 7 },
  { class = "Oracle", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Witch", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 round"
components = "V, S, M (the powdered bones of a creature that died in prison)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "special; see text"
saving_throw = "Will negates, see text"
spell_resistance = "yes"
summary = { text = "Traps a creature in a mad prison until it saves. The target returns confused.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 7: Arcanist, Cleric, Oracle, Sorcerer, Witch, Wizard
Casting time: 1 round
Components: V, S, M (the powdered bones of a creature that died in prison)
Range: close (25 ft. + 5 ft./2 levels)
Duration: special; see text
Saving throw: Will negates, see text
Spell resistance: yes
Target: one creature
Subschool: teleportation
:::

The target is transported to a dark and dank prison in some unspecified horrific demiplane, where
tentacles writhe around, clawed fingers grab at the creature (though they deal no damage), and
harsh, whispering voices speak blasphemies and maddening secrets. At the end of each round within
this terrifying oubliette, the target can attempt a Will saving throw in order to escape the prison.
The saving throw has a penalty equal to the number of rounds the target has spent in the oubliette
(minimum -1 and maximum -5). If the target succeeds at its saving throw, it returns to its former
space. If that space is occupied or otherwise unavailable, the target is shunted to the nearest
available space. When the target returns from the oubliette, it is confused for a number of rounds
equal to the number of rounds of imprisonment (minimum 1), unless it was confined in the oubliette
for 10 or more rounds, in which case the target is affected as if it were subject to an insanity
spell instead.

> _This spell is associated with [Zon-Kuthon](ref/faith/zon-kuthon)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
