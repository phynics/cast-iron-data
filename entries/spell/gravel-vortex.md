+++
id = "ref/spell/gravel-vortex"
kind = "spell"
title = "Gravel Vortex"
aon = "SpellDisplay.aspx?ItemName=Gravel%20Vortex"
source_ids = ["pathfinder-93-forge-of-the-giant-god"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "gravel_vortex", path = "json/spells5.json" },
]
access = [
  { who = "ref/faith/minderhal", strength = "typical" },
]
[[sources]]
publication = "pathfinder-93-forge-of-the-giant-god"
page = "74"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["earth"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (handful of pebbles)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Area", value = "cylinder (20-ft. radius, 40 ft. high)" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "5d6 bludgeoning, then dust hinders sight and travel. Stone giants see through the dust.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Arcanist, Druid, Hunter, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (handful of pebbles)
Range: long (400 ft. + 40 ft./level)
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: yes
Area: cylinder (20-ft. radius, 40 ft. high)
Subschool: creation
Descriptors: earth
:::

You create a hail of tiny pieces of rock and dust that batter and scrape against all things in the
area, dealing 5d6 points of bludgeoning damage. This damage is dealt only once, on the round the
spell is cast. For the remaining duration of the spell, fine dust rains down in the area. Creatures
other than stone giants inside this area take a -4 penalty on Perception skill checks, and the
entire area is treated as difficult terrain. At the end of the spell's duration, the gravel and dust
disappear, leaving no trace of their presence.
