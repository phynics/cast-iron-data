+++
id = "ref/spell/slipstream"
kind = "spell"
title = "Slipstream"
aon = "SpellDisplay.aspx?ItemName=Slipstream"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "slipstream", path = "json/spells9.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "244"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["water"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a few drops of oil and water)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 minutes/level (D)"
saving_throw = "Reflex negates (harmless)"
spell_resistance = "no"
summary = { text = "Wave boosts creature's speed.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Bloodrager, Druid, Hunter, Ranger, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a few drops of oil and water)
Range: touch
Duration: 10 minutes/level (D)
Saving throw: Reflex negates (harmless)
Spell resistance: no
Target: creature touched
Subschool: creation
Descriptors: water
:::

You create a low-cresting wave of water that carries the target along the surface of water or the
ground. When moving across level ground, the target's speed increases by 10 feet. If going downhill,
speed increases by 20 feet instead, but slipstream provides no movement bonus when going uphill.
While swimming, the slipstream increases the target's swim speed by 20 feet - if the target does not
have a swim speed, this spell grants a swim speed of 20 ft.
