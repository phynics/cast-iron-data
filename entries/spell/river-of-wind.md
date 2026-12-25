+++
id = "ref/spell/river-of-wind"
kind = "spell"
title = "River of Wind"
aon = "SpellDisplay.aspx?ItemName=River%20of%20Wind"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "river_of_wind", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "240"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["air"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Occultist", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "120 ft."
effects = [
  { label = "Area", value = "120-ft. line" },
]
duration = "1 round/level"
saving_throw = "Fortitude partial"
spell_resistance = "yes"
summary = { text = "Creates wind that causes nonlethal damage and can knock down or push creatures.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 4: Arcanist, Bloodrager, Druid, Hunter, Magus, Occultist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: 120 ft.
Duration: 1 round/level
Saving throw: Fortitude partial
Spell resistance: yes
Area: 120-ft. line
Descriptors: air
:::

Summoning up the power of the tempest, you direct a current of forceful winds where you please. This
spell creates a 5-foot-diameter line of wind - the direction of the wind is away from your location
when you cast the spell, and remains constant in that direction for the spell duration. Creatures
caught in a river of wind take 4d6 nonlethal damage and are knocked prone. A successful Fortitude
save halves the damage and prevents being knocked prone.

A creature that begins its turn wholly or partially within a river of wind must make a Fortitude
save or be pushed 20 feet in the wind's direction of flow, take 2d6 nonlethal damage, and be knocked
prone - a successful Fortitude save means the creature merely takes 1d6 nonlethal damage. Creatures
under the effect of freedom of movement and creatures with the air subtype are unaffected by a river
of wind.
