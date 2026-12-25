+++
id = "ref/spell/secret-speech"
kind = "spell"
title = "Secret Speech"
aon = "SpellDisplay.aspx?ItemName=Secret%20Speech"
source_ids = ["inner-sea-gods", "pathfinder-17-a-memory-of-darkness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "secret_speech", path = "json/spells15.json" },
]
access = [
  { who = "ref/faith/calistria", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "240"
[[sources]]
publication = "pathfinder-17-a-memory-of-darkness"
page = "62"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "no (harmless)"
summary = { text = "Hide messages in speech for intended listeners. One message at a time.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Bard, Inquisitor, Skald\
2: Arcanist, Cleric, Oracle, Shaman, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: no (harmless)
Target: creature touched
:::

This spell grants the target the ability to send secret messages embedded within normal speech. This
is similar to the secret messages ability of the Bluff skill, but no check is needed; the speaker's
intended recipient always understands the hidden message perfectly, but other listeners cannot
perceive the message at all. The target can send only one message at a time, though it can send that
message to multiple listeners. The secret message is considered to be in the same language the
target is speaking, and intended recipients hear and understand both the actual speech and the
secret message. The target can make itself understood as far as its voice carries.

For example, at a fancy noble's wedding, a jealous former suitor casts this spell on himself before
making a speech. Everyone hears his glowing words of praise, but only his allies hear his secret
message instructing them to attack the groom.

> _This spell is associated with [Calistria](ref/faith/calistria)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
