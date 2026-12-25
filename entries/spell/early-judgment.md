+++
id = "ref/spell/early-judgment"
kind = "spell"
title = "Early Judgment"
aon = "SpellDisplay.aspx?ItemName=Early%20Judgment"
source_ids = ["inner-sea-gods", "faiths-of-balance"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "early_judgment", path = "json/spells13.json" },
]
access = [
  { who = "ref/faith/pharasma", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "233"
[[sources]]
publication = "faiths-of-balance"
page = "29"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one humanoid creature" },
]
duration = "1d4 rounds"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Humanoid is fascinated, confused, or shaken. Effect depends on its alignment.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Witch\
2: Cleric, Inquisitor, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1d4 rounds
Saving throw: Will negates
Spell resistance: yes
Target: one humanoid creature
:::

You show one creature the effect of its life so far and what it might expect when it passes under
Pharasma's impartial gaze at the end of its life. Depending on the creature's alignment and its
adherence to its ethos, you can provide it a brief glimpse of the reward or punishment that waits
for it when it dies by showing it a mental image of its destined plane in the Great Beyond. If the
target is good-aligned, it is fascinated for 1d4 rounds on a failed save. If the target is
neutral-aligned, it is confused for 1d4 rounds on a failed save. If the target is evil-aligned, it
is shaken for 1d4 rounds on a failed save.

> _This spell is associated with [Pharasma](ref/faith/pharasma)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
