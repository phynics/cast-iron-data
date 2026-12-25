+++
id = "ref/spell/shared-sacrifice"
kind = "spell"
title = "Shared Sacrifice"
aon = "SpellDisplay.aspx?ItemName=Shared%20Sacrifice"
source_ids = ["inner-sea-gods", "faiths-of-corruption"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shared_sacrifice", path = "json/spells9.json" },
]
access = [
  { who = "ref/faith/asmodeus", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "240"
[[sources]]
publication = "faiths-of-corruption"
page = "28"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["evil"]
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 round"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Split your hit point damage with the target. Ends if you move out of range.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 2: Cleric, Oracle, Shaman, Warpriest, Witch\
3: Antipaladin, Summoner, Unchained Summoner
Casting time: 1 round
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Descriptors: evil
:::

You create a link to a target and can direct pain and damage through this link. You take only half
damage from effects and attacks that deal hit point damage. The target of this spell takes the
remainder of the damage. Forms of harm that do not involve hit points, such as charm effects,
temporary ability damage, level drain, and death effects cannot be shared through this link. If you
suffer a reduction in hit points because of a lowered Constitution score, the reduction is not split
with the target of this spell because it is not hit point damage. When the spell ends, subsequent
damage is no longer divided between the subject and you, but damage already split is not reassigned
back to you.

If you and the target of the spell move out of range of each other, the spell immediately ends.

> _This spell is associated with [Asmodeus](ref/faith/asmodeus)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
