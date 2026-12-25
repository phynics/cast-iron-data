+++
id = "ref/spell/channel-vigor"
kind = "spell"
title = "Channel Vigor"
aon = "SpellDisplay.aspx?ItemName=Channel%20Vigor"
source_ids = ["inner-sea-gods", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "channel_vigor", path = "json/spells2.json" },
]
access = [
  { who = "ref/faith/irori", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "231"
[[sources]]
publication = "gods-and-magic"
page = "23"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Gain haste, or +4 or +6 on some checks and saves. Change focus as a move action.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Bloodrager, Cleric, Inquisitor, Investigator, Magus, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

You focus the energy of your mind, body, and spirit into a specific part of your being, granting
yourself an exceptional ability to perform certain tasks. When you cast the spell, choose one of the
following portions of your self as your focus target. Thereafter, you may change the focus target as
a move action. You can gain the benefit of only one channel vigor spell at a time.

_Limbs:_ You gain the benefits of a haste spell.

_Mind:_ You gain a +4 competence bonus on Knowledge and Perception skill checks and on ranged attack
rolls.

_Spirit:_ You gain a +6 competence bonus on Will saving throws and Bluff and Intimidate checks.

_Torso:_ You gain a +6 competence bonus on Fortitude saving throws and
[concentration](ref/rule/concentration) checks.

> _This spell is associated with [Irori](ref/faith/irori)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
