+++
id = "ref/spell/tap-inner-beauty"
kind = "spell"
title = "Tap Inner Beauty"
aon = "SpellDisplay.aspx?ItemName=Tap%20Inner%20Beauty"
source_ids = ["inner-sea-gods", "faiths-of-purity"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tap_inner_beauty", path = "json/spells10.json" },
]
access = [
  { who = "ref/faith/shelyn", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "243"
[[sources]]
publication = "faiths-of-purity"
page = "29"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, M (a tiny mirror)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+2 insight on Charisma checks and Cha skills.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Bard, Cleric, Oracle, Skald, Warpriest, Witch
Casting time: 1 standard action
Components: V, M (a tiny mirror)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell allows you to tap into the natural beauty of your soul and let it shine from your eyes
and your speech. While the spell is active, you gain a +2 insight bonus on all Charisma ability
checks and Charisma-based skill checks.

> _This spell is associated with [Shelyn](ref/faith/shelyn)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
