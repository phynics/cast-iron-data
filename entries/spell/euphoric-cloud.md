+++
id = "ref/spell/euphoric-cloud"
kind = "spell"
title = "Euphoric Cloud"
aon = "SpellDisplay.aspx?ItemName=Euphoric%20Cloud"
source_ids = ["advanced-class-guide", "dark-markets-a-guide-to-katapesh"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "euphoric_cloud", path = "json/spells4.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "181"
[[sources]]
publication = "dark-markets-a-guide-to-katapesh"
page = "57"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["poison"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (rare mushrooms worth 5 gp)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "fog spreads in 20-ft. radius, 20 ft. high" },
]
duration = "1 round/level"
saving_throw = "Fortitude negates (see text)"
spell_resistance = "no"
summary = { text = "Fog obscures vision and fascinates living creatures.", publication = "advanced-class-guide", page = "165" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Druid, Hunter, Magus, Mesmerist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (rare mushrooms worth 5 gp)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level
Saving throw: Fortitude negates (see text)
Spell resistance: no
Effect: fog spreads in 20-ft. radius, 20 ft. high
Subschool: creation
Descriptors: poison
:::

You create a bank of fog similar to that created by fog cloud except its vapors are intoxicating.
Living creatures in the cloud become fascinated. This condition lasts as long as a creature is in
the cloud and for 1d4+1 rounds after it leaves. Any creature that succeeds at its save but remains
in the cloud must continue to save each round on your turn.
