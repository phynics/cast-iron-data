+++
id = "ref/spell/unwelcome-halo"
kind = "spell"
title = "Unwelcome Halo"
aon = "SpellDisplay.aspx?ItemName=Unwelcome%20Halo"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unwelcome_halo", path = "json/spells11.json" },
]
access = [
  { who = "ref/faith/sarenrae", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "244"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["light"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one nongood creature" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Nongood foe glows; plain darkness can't hide it. Sheds light in a 20-ft. radius.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 1: Arcanist, Cleric, Oracle, Paladin, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Target: one nongood creature
Descriptors: light
:::

This spell causes the target to glow as if surrounded by a halo of light. This halo sheds normal
light in a 20-foot radius from the creature, and increases the light level by one step for an
additional 20 feet. This halo makes it impossible for the creature to gain concealment in nonmagical
darkness, and in dim or darker conditions, the creature's glow can be seen even if it is not within
direct line of sight.

If unwelcome halo is brought into an area of magical darkness (or vice versa), the effects of both
spells are temporarily negated, so that the otherwise prevailing light conditions exist within the
overlapping fields of effect.

> _This spell is associated with [Sarenrae](ref/faith/sarenrae)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
