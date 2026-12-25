+++
id = "ref/spell/planetarium"
kind = "spell"
title = "Planetarium"
aon = "SpellDisplay.aspx?ItemName=Planetarium"
source_ids = ["people-of-the-stars"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "planetarium", path = "json/spells7.json" },
]
[[sources]]
publication = "people-of-the-stars"
page = "28"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "15-ft.-radius spherical projection of night sky" },
]
duration = "concentration + 3 rounds"
saving_throw = "Will disbelief (harmless)"
spell_resistance = "no"
summary = { text = "Project the current night sky in a 15-ft. sphere. Works indoors and underground.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Arcanist, Bard, Cleric, Druid, Hunter, Oracle, Skald, Sorcerer, Summoner, Unchained Summoner, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: concentration + 3 rounds
Saving throw: Will disbelief (harmless)
Spell resistance: no
Effect: 15-ft.-radius spherical projection of night sky
Subschool: figment
:::

You project an image of the night sky based on your current location and the local time, allowing
you to observe the heavens and all of its celestial bodies and features even during the daytime,
indoors, or underground. Anyone within the planetarium's sphere can see the projection, though
outside of the sphere the image becomes grainy and indistinct.
