+++
id = "ref/spell/seismic-fissure"
kind = "spell"
title = "Seismic Fissure"
aon = "SpellDisplay.aspx?ItemName=Seismic%20Fissure"
source_ids = ["wilderness-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "seismic_fissure", path = "json/spells15.json" },
]
[[sources]]
publication = "wilderness-origins"
page = "27"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["earth"]
levels = [
  { class = "Druid", level = 7 },
  { class = "Shaman", level = 7 },
]
casting_time = "1 standard action"
components = "V, S"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Effect", value = "10-ft.-by-80-ft. fissure in the earth, 40 ft. deep" },
]
duration = "instantaneous"
saving_throw = "Reflex negates"
spell_resistance = "no"
summary = { text = "Open a 40-ft.-deep fissure creatures can fall into. Creatures beside it may fall prone.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 7: Druid, Shaman
Casting time: 1 standard action
Components: V, S
Range: long (400 ft. + 40 ft./level)
Duration: instantaneous
Saving throw: Reflex negates
Spell resistance: no
Effect: 10-ft.-by-80-ft. fissure in the earth, 40 ft. deep
Descriptors: earth
:::

With a thrust of tectonic energy, you split the earth. Each creature standing in the area where the
fissure opens must succeed at a Reflex saving throw to avoid falling into the rift. Those standing
adjacent to the fissure when it is created must succeed at a Reflex save or be knocked prone by
tremors. This spell is effective only when cast on an area of dirt, earth, sand, or stone.
