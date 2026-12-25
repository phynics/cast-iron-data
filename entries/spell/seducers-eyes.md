+++
id = "ref/spell/seducers-eyes"
kind = "spell"
title = "Seducer's Eyes"
aon = "SpellDisplay.aspx?ItemName=Seducer%27s%20Eyes"
source_ids = ["inner-sea-gods", "faiths-of-balance"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "seducers_eyes", path = "json/spells15.json" },
]
access = [
  { who = "ref/faith/calistria", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "240"
[[sources]]
publication = "faiths-of-balance"
page = "28"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["charm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Up to +5 on Charisma skills with potential admirers. +1, plus 1 per 4 caster levels.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Arcanist, Bard, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 10 minutes/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: charm
Descriptors: mind-affecting
:::

You gain a bonus on Charisma-based skill checks equal to 1 + 1 for every 4 caster levels you possess
(to a maximum of +5), but only when interacting with those who might conceivably find you sexually
attractive. You do not gain this bonus against those you or your allies are attacking or
threatening.

> _This spell is associated with [Calistria](ref/faith/calistria)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
