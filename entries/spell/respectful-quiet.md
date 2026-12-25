+++
id = "ref/spell/respectful-quiet"
kind = "spell"
title = "Respectful Quiet"
aon = "SpellDisplay.aspx?ItemName=Respectful%20Quiet"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "respectful_quiet", path = "json/spells8.json" },
]
access = [
  { name = "Chelaxian", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "222"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 5 },
  { class = "Inquisitor", level = 3 },
  { class = "Oracle", level = 5 },
  { class = "Skald", level = 3 },
  { class = "Warpriest", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Targets", value = "any number of creatures in a 30-ft.-radius burst" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Silence targets (they still hear); +10 Stealth. Any number in a 30-ft. burst.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Bard, Inquisitor, Skald\
5: Cleric, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level (D)
Saving throw: Will negates
Spell resistance: yes
Targets: any number of creatures in a 30-ft.-radius burst
Subschool: glamer
:::

> _The following spell is available to the indicated race or ethnicity: Chelaxian_

All targets are rendered silent, as per silence. The silence affects the entirety of each creature
but does not extend beyond. However, the silence is one-way-sounds from outside the creatures'
spaces can still enter. Quieted creatures gain a +10 circumstance bonus on Stealth checks.
