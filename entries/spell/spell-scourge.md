+++
id = "ref/spell/spell-scourge"
kind = "spell"
title = "Spell Scourge"
aon = "SpellDisplay.aspx?ItemName=Spell%20Scourge"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "spell_scourge", path = "json/spells9.json" },
]
access = [
  { who = "ref/faith/nethys", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "243"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 7 },
  { class = "Oracle", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Witch", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous or 1d4 rounds; see text"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Strip a foe of helpful spells, or confuse it. Confused 1d4 rounds if it had none.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 7: Arcanist, Cleric, Oracle, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous or 1d4 rounds; see text
Saving throw: Will negates
Spell resistance: yes
Target: one creature
:::

A whip of cracking magical might appears in your hand, allowing you lash spells from the mind of
enemy spellcasters. With a lash of bluish-purple energy, you strip many protective spells and
effects from a single creature. If the target of this spell is currently under the effects of any
harmless spells or effects, it must succeed at a Will save or all of those spells and effects end,
stripping the target of the benefit of those spells. If the target is not currently under the effect
of least one harmless spell, the target is instead confused for 1d4 rounds.

> _This spell is associated with [Nethys](ref/faith/nethys)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
