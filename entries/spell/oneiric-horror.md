+++
id = "ref/spell/oneiric-horror"
kind = "spell"
title = "Oneiric Horror"
aon = "SpellDisplay.aspx?ItemName=Oneiric%20Horror"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "oneiric_horror", path = "json/spells7.json" },
]
[[sources]]
publication = "occult-adventures"
page = "179"

[fields]
kind = "spell"
school = "illusion"
subschools = ["phantasm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 2 },
  { class = "Medium", level = 1 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Distract and fatigue the target with a creature from its nightmares.", publication = "occult-adventures", page = "145" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Medium\
2: Bard, Mesmerist, Psychic, Skald\
3: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: one living creature
Subschool: phantasm
Descriptors: mind-affecting
:::

You cause the subject to believe it is being attacked by a creature out of its nightmares. Each
round, the subject makes a full-attack action against the creature. A flying creature can still
attempt a Fly check to hover. Each round on its turn after making a full attack against the
imaginary creature, the subject can attempt a new saving throw to end the effect. The subject is
fatigued for 1 minute after the spell ends.
