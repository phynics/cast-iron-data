+++
id = "ref/spell/firebelly"
kind = "spell"
title = "Firebelly"
aon = "SpellDisplay.aspx?ItemName=Firebelly"
source_ids = ["inner-sea-gods", "pathfinder-62-curse-of-the-ladys-light"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "firebelly", path = "json/spells4.json" },
]
access = [
  { who = "ref/faith/torag", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "234"
[[sources]]
publication = "pathfinder-62-curse-of-the-ladys-light"
page = "75"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Alchemist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Investigator", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "Reflex half, see text"
spell_resistance = "yes"
summary = { text = "Fire resistance 5; breathe a cone for 1d4 fire. Each breath uses 1 min of duration.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Alchemist, Bloodrager, Cleric, Druid, Hunter, Investigator, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 1 minute/level
Saving throw: Reflex half, see text
Spell resistance: yes
Target: you
:::

A magical fire warms your belly, granting fire resistance 5 and making your gut hot to the touch
(but not enough to damage you or anything else). As a standard action, you can breathe a 15-foot
cone of flame that deals 1d4 points of fire damage (Reflex half, SR applies). Each time you use this
breath weapon, reduce the remaining duration of the spell by 1 minute.

> _This spell is associated with [Torag](ref/faith/torag)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
