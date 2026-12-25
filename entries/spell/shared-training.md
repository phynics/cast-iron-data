+++
id = "ref/spell/shared-training"
kind = "spell"
title = "Shared Training"
aon = "SpellDisplay.aspx?ItemName=Shared%20Training"
source_ids = ["blood-of-the-ancients"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shared_training", path = "json/spells9.json" },
]
access = [
  { who = "ref/race/elf", strength = "common" },
]
[[sources]]
publication = "blood-of-the-ancients"
page = "15"

[fields]
kind = "spell"
school = "divination"
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 3 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 2 },
  { class = "Psychic", level = 3 },
  { class = "Ranger", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "you plus one willing creature per 3 levels, no two of which can be more than 30 ft. apart" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Grant allies a teamwork feat that you have. Up to four feats at high level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Bard, Hunter, Inquisitor, Magus, Paladin, Ranger, Skald\
3: Arcanist, Cleric, Oracle, Psychic, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Targets: you plus one willing creature per 3 levels, no two of which can be more than 30 ft. apart
Descriptors: mind-affecting
:::

Select one teamwork feat you have. You can grant this feat to allies within range for the duration
of the spell. Allies do not need to meet the prerequisites of this teamwork feat. At caster level
9th, you can grant two teamwork feats you have to your allies. At caster level 13th, you can grant
three teamwork feats, and at caster level 17th, you can grant up to four teamwork feats.
