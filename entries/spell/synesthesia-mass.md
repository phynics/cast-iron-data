+++
id = "ref/spell/synesthesia-mass"
kind = "spell"
title = "Mass Synesthesia"
aon = "SpellDisplay.aspx?ItemName=Synesthesia%2C%20Mass"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "synesthesia_mass", path = "json/spells10.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/synesthesia" },
]
[[sources]]
publication = "occult-adventures"
page = "188"

[fields]
kind = "spell"
school = "illusion"
subschools = ["phantasm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Mesmerist", level = 5 },
  { class = "Psychic", level = 7 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Targets", value = "one or more living creatures, no two of which can be more than 30 ft. apart" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "As synesthesia, but affecting multiple creatures.", publication = "occult-adventures", page = "149" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 5: Mesmerist\
7: Psychic
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Targets: one or more living creatures, no two of which can be more than 30 ft. apart
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Subschool: phantasm
Descriptors: mind-affecting
:::

### Mass Synesthesia

This spell functions like [synesthesia](ref/spell/synesthesia), except as noted above.
