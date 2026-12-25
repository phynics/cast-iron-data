+++
id = "ref/spell/haze-of-dreams"
kind = "spell"
title = "Haze of Dreams"
aon = "SpellDisplay.aspx?ItemName=Haze%20of%20Dreams"
source_ids = ["inner-sea-gods", "faiths-of-purity"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "haze_of_dreams", path = "json/spells5.json" },
]
access = [
  { who = "ref/faith/desna", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "235"
[[sources]]
publication = "faiths-of-purity"
page = "28"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["charm"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, M (pinch of sand)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Waking dreams slow one enemy to half speed. Does not stack with slow.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Bard, Cleric, Inquisitor, Oracle, Paladin, Shaman, Skald, Warpriest, Witch
Casting time: 1 standard action
Components: V, M (pinch of sand)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: charm
Descriptors: emotion, mind-affecting
:::

You fill an enemy's head with waking dreams, a reminder of the pleasures, delights, and terrors to
be found in the dream world. While in this strange dream state, the target moves at half its normal
speed (round down to the next 5-foot increment), which affects the creature's jumping distance as
normal for decreased speed.

Multiple haze of dreams effects do not stack, nor does this spell's effect stack with slow.

> _This spell is associated with [Desna](ref/faith/desna)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
