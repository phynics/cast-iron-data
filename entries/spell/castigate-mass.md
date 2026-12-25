+++
id = "ref/spell/castigate-mass"
kind = "spell"
title = "Mass Castigate"
aon = "SpellDisplay.aspx?ItemName=Castigate%2C%20Mass"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "castigate_mass", path = "json/spells2.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/castigate" },
]
[[sources]]
publication = "advanced-players-guide"
page = "210"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "fear", "language-dependent", "mind-affecting"]
levels = [
  { class = "Inquisitor", level = 5 },
  { class = "Mesmerist", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Targets", value = "one creature/level, no two of which can be more than 30 ft. apart" },
]
duration = "1 round/level or 1 round; see text"
saving_throw = "Will partial"
spell_resistance = "yes"
summary = { text = "As castigate, but affects multiple creatures.", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 5: Inquisitor, Mesmerist
Casting time: 1 standard action
Components: V, S, DF
Range: medium (100 ft. + 10 ft./level)
Targets: one creature/level, no two of which can be more than 30 ft. apart
Duration: 1 round/level or 1 round; see text
Saving throw: Will partial
Spell resistance: yes
Subschool: compulsion
Descriptors: emotion, fear, language-dependent, mind-affecting
:::

### Mass Castigate

This spell functions as [castigate](ref/spell/castigate), except it affects many creatures.
