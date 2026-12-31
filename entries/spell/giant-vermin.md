+++
id = "ref/spell/giant-vermin"
kind = "spell"
title = "Giant Vermin"
aon = "SpellDisplay.aspx?ItemName=Giant%20Vermin"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "giant_vermin", path = "json/spells13.json" },
]
[[sources]]
publication = "core-rulebook"
page = "290"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Cleric", level = 4 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Shaman", level = 4 },
  { class = "Warpriest", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "1 or more vermin, no two of which can be more than 30 ft. apart" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Turns centipedes, scorpions, or spiders into giant vermin.", publication = "core-rulebook", page = "227" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Cleric, Druid, Hunter, Oracle, Shaman, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: none
Spell resistance: yes
Targets: 1 or more vermin, no two of which can be more than 30 ft. apart
:::

You turn a number of normal-sized centipedes, scorpions, or spiders into their giant counterparts
(see [giant centipede](ref/monster/centipede-giant-centipede),
[giant scorpion](ref/monster/scorpion-giant-scorpion), and
[giant spider](ref/monster/spider-giant-spider)). Only one type of vermin can be transmuted (so a
single casting cannot affect both a centipede and a spider). The number of vermin which can be
affected by this spell depends on your caster level, as noted on the table below.

Giant vermin created by this spell do not attempt to harm you, but your control of such creatures is
limited to simple commands ("Attack," "Defend," "Stop," and so forth). Orders to attack a certain
creature when it appears or guard against a particular occurrence are too complex for the vermin to
understand. Unless commanded to do otherwise, the giant vermin attack whomever or whatever is near
them.

|Caster Level|Centipedes|Scorpions|Spiders|
| --- | --- | --- | --- |
|9th or lower|3|1|2|
|10th-13th|4|2|3|
|14th-17th|6|3|4|
|18th-19th|8|4|5|
|20th or higher|12|6|8|
