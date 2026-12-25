+++
id = "ref/spell/face-of-the-devourer"
kind = "spell"
title = "Face of the Devourer"
aon = "SpellDisplay.aspx?ItemName=Face%20of%20the%20Devourer"
source_ids = ["inner-sea-gods", "pathfinder-23-the-impossible-eye"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "face_of_the_devourer", path = "json/spells4.json" },
]
access = [
  { who = "ref/faith/rovagug", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "233"
[[sources]]
publication = "pathfinder-23-the-impossible-eye"
page = "65"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Adept", level = 1 },
  { class = "Antipaladin", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Hideous face grants a bite and +4 on Intimidate. The bite deals 1d6 if Medium.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Adept, Antipaladin, Arcanist, Bloodrager, Cleric, Druid, Hunter, Oracle, Red Mantis Assassin, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Subschool: polymorph
:::

You transform the target's face into a hideous shape, such as a half-melted visage with insect legs
instead of teeth, seeping pits instead of eyes, and suckered tongues dangling from its misshapen
mouth. You do not choose what shape the target's face takes, and the shape is different every time
you cast the spell. This transformation does not interfere with the target's senses or its ability
to breathe, though it might prevent it from speaking. The target gains a +4 circumstance bonus on
Intimidate checks.

If the target does not normally have a bite attack, it gains a bite attack as a natural weapon for
the duration of the spell. This bite attack deals 1d6 points of damage if the target is Medium, 1d4
points of damage if the target is Small, or 1d8 points of damage if the creature is Large. The
target may use this bite as a primary attack or a secondary attack.

> _This spell is associated with [Rovagug](ref/faith/rovagug)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
