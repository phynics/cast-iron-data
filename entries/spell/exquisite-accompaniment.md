+++
id = "ref/spell/exquisite-accompaniment"
kind = "spell"
title = "Exquisite Accompaniment"
aon = "SpellDisplay.aspx?ItemName=Exquisite%20Accompaniment"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "exquisite_accompaniment", path = "json/spells4.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "219"

[fields]
kind = "spell"
school = "illusion"
subschools = ["shadow"]
descriptors = ["shadow"]
levels = [
  { class = "Bard", level = 3 },
  { class = "Skald", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Effect", value = "phantom instrument" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Instrument maintains bardic performance for you.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Bard, Skald
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Effect: phantom instrument
Subschool: shadow
Descriptors: shadow
:::

You create a phantom instrument, a glowing construct of magic in the form of a portable musical
instrument of your choice. The instrument floats beside you, moving as you move (even if you
teleport). It cannot be damaged, but can be dispelled. The instrument plays as you direct, and as
long as it plays, you do not have to expend rounds of bardic performance from your daily allotment
to maintain an effect. Activating a bardic performance or switching to a new effect still costs a
round of your overall bardic performances per day.
