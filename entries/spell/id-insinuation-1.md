+++
id = "ref/spell/id-insinuation-1"
kind = "spell"
title = "Id Insinuation I"
aon = "SpellDisplay.aspx?ItemName=Id%20Insinuation%20I"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "id_insinuation_1", path = "json/spells5.json" },
]
[[sources]]
publication = "occult-adventures"
page = "173"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Psychic", level = 2 },
]
casting_time = "1 standard action"
components = "S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "concentration + 1 round"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Confuse one creature for the duration of your concentration + 1 round.", publication = "occult-adventures", page = "150" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Psychic
Casting time: 1 standard action
Components: S
Range: close (25 ft. + 5 ft./2 levels)
Duration: concentration + 1 round
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: mind-affecting
:::

By invading the mind of a creature with your psychic presence, you can isolate parts of its mind,
preventing the target from functioning in a coherent manner. The target is confused as long as you
concentrate on it plus 1 additional round. A successful Will save negates this effect.
