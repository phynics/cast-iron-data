+++
id = "ref/spell/inheritors-smite"
kind = "spell"
title = "Inheritor's Smite"
aon = "SpellDisplay.aspx?ItemName=Inheritor%27s%20Smite"
source_ids = ["inner-sea-gods", "pathfinder-26-the-sixfold-trial"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "inheritors_smite", path = "json/spells14.json" },
]
access = [
  { who = "ref/faith/iomedae", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "236"
[[sources]]
publication = "pathfinder-26-the-sixfold-trial"
page = "71"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 swift action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Next melee attack gets +5 to hit and can push. Use it by the end of your next turn.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Cleric, Inquisitor, Oracle, Paladin, Warpriest
Casting time: 1 swift action
Components: V, S, DF
Range: personal
Duration: see text
Saving throw: none
Spell resistance: no
Target: you
:::

You channel the power of righteousness into your weapon arm, allowing you to strike with great
force. Your next melee attack (if made before the end of your next turn) gains a +5 sacred bonus on
the attack roll. If the attack hits, you may immediately attempt a bull rush combat maneuver (with a
+5 sacred bonus on your combat maneuver check) against the target without provoking an attack of
opportunity; if your combat maneuver check exceeds the defender's CMD by more than 5, you do not
need to move with the target to push it back more than 5 feet.

> _This spell is associated with [Iomedae](ref/faith/iomedae)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
