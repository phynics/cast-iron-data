+++
id = "ref/spell/abadars-truthtelling"
kind = "spell"
title = "Abadar's Truthtelling"
aon = "SpellDisplay.aspx?ItemName=Abadar%27s%20Truthtelling"
source_ids = ["inner-sea-gods", "pathfinder-8-seven-days-to-the-grave", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "abadars_truthtelling", path = "json/spells.json" },
]
access = [
  { who = "ref/faith/abadar", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "228"
[[sources]]
publication = "pathfinder-8-seven-days-to-the-grave"
page = "71"
[[sources]]
publication = "gods-and-magic"
page = "5"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Cleric, Inquisitor, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Target: creature touched
Subschool: compulsion
Descriptors: mind-affecting
:::

This spell functions identically to the spell [zone of truth](ref/spell/zone-of-truth), except as
noted above. The target momentarily takes on the semblance of a being of perfect order, like an
archon or inevitable, so that all who can see the target know it is affected by the spell. This
divine guise flickers over the target for only an instant and does not allow it to pass as a member
of a different race.

> _This spell is associated with [Abadar](ref/faith/abadar)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
