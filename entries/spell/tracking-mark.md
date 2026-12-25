+++
id = "ref/spell/tracking-mark"
kind = "spell"
title = "Tracking Mark"
aon = "SpellDisplay.aspx?ItemName=Tracking%20Mark"
source_ids = ["inner-sea-gods", "pathfinder-32-rivers-run-red"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tracking_mark", path = "json/spells10.json" },
]
access = [
  { who = "ref/faith/erastil", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "243"
[[sources]]
publication = "pathfinder-32-rivers-run-red"
page = "71"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "S, DF"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "10 minutes/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Track one creature more easily; +5 to spot it. Survival DCs to track it drop by 5.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 1: Bloodrager, Cleric, Druid, Hunter, Oracle, Paladin, Ranger, Warpriest
Casting time: 1 standard action
Components: S, DF
Range: long (400 ft. + 40 ft./level)
Duration: 10 minutes/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: one creature
:::

You gain a supernatural ability to detect tracks and other clues left behind by the target. You
treat the DCs of all Survival checks made to track the target as if they were 5 lower than normal,
and you gain a +5 bonus on Perception checks made to notice the target if it is using Stealth or
recognize it if it is using Disguise.

> _This spell is associated with [Erastil](ref/faith/erastil)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
