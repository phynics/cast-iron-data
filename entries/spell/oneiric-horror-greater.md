+++
id = "ref/spell/oneiric-horror-greater"
kind = "spell"
title = "Greater Oneiric Horror"
aon = "SpellDisplay.aspx?ItemName=Oneiric%20Horror%2C%20Greater"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "oneiric_horror_greater", path = "json/spells7.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/oneiric-horror" },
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
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 4 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round/level (D)"
saving_throw = "Will negates, Fortitude negates, see text"
spell_resistance = "yes"
summary = { text = "As oneiric horror, plus Str damage.", publication = "occult-adventures", page = "145" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Medium\
3: Mesmerist\
4: Bard, Psychic, Skald\
5: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Target: one living creature
Duration: 1 round/level (D)
Saving throw: Will negates, Fortitude negates, see text
Spell resistance: yes
Subschool: phantasm
Descriptors: mind-affecting
:::

### Greater Oneiric Horror

This spell functions as [oneiric horror](ref/spell/oneiric-horror) except each round the subject
fails its Will save, it takes 1 point of Strength damage, and after the spell ends, the subject must
succeed at a Fortitude save or be fatigued for a number of minutes equal to the number of rounds
spent under the spell's effect.
