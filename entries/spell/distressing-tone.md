+++
id = "ref/spell/distressing-tone"
kind = "spell"
title = "Distressing Tone"
aon = "SpellDisplay.aspx?ItemName=Distressing%20Tone"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "distressing_tone", path = "json/spells13.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "217"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["sonic"]
levels = [
  { class = "Bard", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Skald", level = 2 },
]
casting_time = "1 round"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "1d4 living creatures" },
]
duration = "1 round/level"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Sound sickens 1d4 creatures.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 2: Bard, Inquisitor, Skald
Casting time: 1 round
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Fortitude negates
Spell resistance: yes
Target: 1d4 living creatures
Descriptors: sonic
:::

You create a powerful tone that vibrates living flesh. Targets must save or gain the sickened
condition. Creatures that are immune to critical hits are immune to this spell.
