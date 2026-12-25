+++
id = "ref/spell/flare"
kind = "spell"
title = "Flare"
aon = "SpellDisplay.aspx?ItemName=Flare"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "flare", path = "json/spells4.json" },
]
[[sources]]
publication = "core-rulebook"
page = "284"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["light"]
levels = [
  { class = "Arcanist", level = 0 },
  { class = "Bard", level = 0 },
  { class = "Druid", level = 0 },
  { class = "Hunter", level = 0 },
  { class = "Magus", level = 0 },
  { class = "Medium", level = 0 },
  { class = "Mesmerist", level = 0 },
  { class = "Occultist", level = 0 },
  { class = "Psychic", level = 0 },
  { class = "Skald", level = 0 },
  { class = "Sorcerer", level = 0 },
  { class = "Wizard", level = 0 },
]
casting_time = "1 standard action"
components = "V"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "burst of light" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Dazzles one creature (-1 on attack rolls).", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 0: Arcanist, Bard, Druid, Hunter, Magus, Medium, Mesmerist, Occultist, Psychic, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Fortitude negates
Spell resistance: yes
Effect: burst of light
Descriptors: light
:::

This cantrip creates a burst of light. If you cause the light to burst in front of a single
creature, that creature is dazzled for 1 minute unless it makes a successful Fortitude save.
Sightless creatures, as well as creatures already dazzled, are not affected by flare.
