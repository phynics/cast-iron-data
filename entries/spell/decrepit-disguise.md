+++
id = "ref/spell/decrepit-disguise"
kind = "spell"
title = "Decrepit Disguise"
aon = "SpellDisplay.aspx?ItemName=Decrepit%20Disguise"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "decrepit_disguise", path = "json/spells3.json" },
]
[[sources]]
publication = "occult-adventures"
page = "163"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Medium", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one object of no more than 10 cu. ft./level" },
]
duration = "1 day/level"
saving_throw = "none (object) or Will disbelief (if interacted with)"
spell_resistance = "no"
summary = { text = "Make an object seem worthless.", publication = "occult-adventures", page = "145" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Arcanist, Bard, Medium, Mesmerist, Occultist, Psychic, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 day/level
Saving throw: none (object) or Will disbelief (if interacted with)
Spell resistance: no
Target: one object of no more than 10 cu. ft./level
Subschool: glamer
:::

You make an object seem like a worthless version of itself. A masterwork or magic sword could seem
to be a useless, rusting, discarded blade, and a luxurious throne could appear to be a decrepit
wooden chair. If used against an attended object, the wielder can immediately attempt a Will save to
disbelieve the effect. Decrepit disguise counters and dispels
[quintessence](ref/spell/quintessence).

Decrepit disguise can be made permanent with a [permanency](ref/spell/permanency) spell by a caster
of 9th level or higher for the cost of 500 gp.
