+++
id = "ref/spell/invigorate-mass"
kind = "spell"
title = "Mass Invigorate"
aon = "SpellDisplay.aspx?ItemName=Invigorate%2C%20Mass"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "invigorate_mass", path = "json/spells14.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/invigorate" },
]
[[sources]]
publication = "advanced-players-guide"
page = "230"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
levels = [
  { class = "Bard", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 4 },
  { class = "Skald", level = 3 },
]
casting_time = "1 standard action"
components = "V"
range = "touch"
effects = [
  { label = "Targets", value = "creatures touched, up to one/level" },
]
duration = "10 minutes/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "As invigorate, but multiple creatures.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Bard, Mesmerist, Skald\
4: Psychic
Casting time: 1 standard action
Components: V
Range: touch
Targets: creatures touched, up to one/level
Duration: 10 minutes/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Subschool: figment
:::

### Mass Invigorate

This spell works as [invigorate](ref/spell/invigorate), except that it affects multiple creatures.
