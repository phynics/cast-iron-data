+++
id = "ref/spell/rebuke"
kind = "spell"
title = "Rebuke"
aon = "SpellDisplay.aspx?ItemName=Rebuke"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rebuke", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "238"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["sonic"]
levels = [
  { class = "Inquisitor", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "20 ft."
effects = [
  { label = "Area", value = "20-ft.-radius burst centered on you" },
]
duration = "instantaneous"
saving_throw = "Fortitude partial"
spell_resistance = "yes"
summary = { text = "Foes take 1d8 damage/two caster levels (max 5d8).", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 4: Inquisitor
Casting time: 1 standard action
Components: V, S, DF
Range: 20 ft.
Duration: instantaneous
Saving throw: Fortitude partial
Spell resistance: yes
Area: 20-ft.-radius burst centered on you
Descriptors: sonic
:::

Your wrathful words cause physical harm to your enemies. Your enemies take 1d8 points of damage per
two caster levels (maximum 5d8) and are staggered for 1 round. Half of this damage is sonic damage,
but the other half results directly from divine power and is therefore not subject to being reduced
by resistance to sonic-based attacks. Rebuke is especially devastating to foes who worship your god,
inflicting 1d6 points of damage per caster level (maximum 10d6) and stunning them for 1d4 rounds. A
successful Fortitude save halves the damage and negates the staggering or stunning effect.

Enemies do not need to hear a rebuke to be harmed by it, but it is negated by magical silence.
