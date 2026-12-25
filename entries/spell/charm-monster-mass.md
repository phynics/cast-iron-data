+++
id = "ref/spell/charm-monster-mass"
kind = "spell"
title = "Mass Charm Monster"
aon = "SpellDisplay.aspx?ItemName=Charm%20Monster%2C%20Mass"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "charm_monster_mass", path = "json/spells2.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/charm-monster" },
]
[[sources]]
publication = "core-rulebook"
page = "254"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["charm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Bard", level = 6 },
  { class = "Mesmerist", level = 6 },
  { class = "Occultist", level = 6 },
  { class = "Psychic", level = 8 },
  { class = "Skald", level = 6 },
  { class = "Sorcerer", level = 8 },
  { class = "Summoner", level = 6 },
  { class = "Witch", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "One or more creatures, no two of which can be more than 30 ft. apart" },
]
duration = "1 day/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "As charm monster, but all within 30 ft.", publication = "core-rulebook", page = "226" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 6: Bard, Mesmerist, Occultist, Skald, Summoner\
8: Arcanist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V
Range: close (25 ft. + 5 ft./2 levels)
Targets: One or more creatures, no two of which can be more than 30 ft. apart
Duration: 1 day/level
Saving throw: Will negates
Spell resistance: yes
Subschool: charm
Descriptors: mind-affecting
:::

### Mass Charm Monster

This spell functions like [charm monster](ref/spell/charm-monster), except that mass charm monster
affects a number of creatures whose combined HD do not exceed twice your level, or at least one
creature regardless of HD. If there are more potential targets than you can affect, you choose them
one at a time until you must choose a creature with too many HD to affect.
