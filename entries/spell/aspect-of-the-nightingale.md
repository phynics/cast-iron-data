+++
id = "ref/spell/aspect-of-the-nightingale"
kind = "spell"
title = "Aspect of the Nightingale"
aon = "SpellDisplay.aspx?ItemName=Aspect%20of%20the%20Nightingale"
source_ids = ["inner-sea-gods", "pathfinder-50-night-of-frozen-shadows"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aspect_of_the_nightingale", path = "json/spells.json" },
]
access = [
  { who = "ref/faith/shelyn", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "228"
[[sources]]
publication = "pathfinder-50-night-of-frozen-shadows"
page = "75"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+2 on singing and Diplomacy; roll twice vs. a charm. Reroll once per minute.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bard, Cleric, Druid, Hunter, Inquisitor, Oracle, Paladin, Ranger, Shaman, Skald, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
Subschool: polymorph
:::

You take on an aspect of a nightingale. Your voice becomes clear and pleasant. You gain a +2
competence bonus on Perform (sing) checks and a +2 competence bonus on Diplomacy checks. Once per
minute, if you are subject to a charm effect that allows a saving throw, you may roll twice and take
the more favorable result.

> _This spell is associated with [Shelyn](ref/faith/shelyn)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
