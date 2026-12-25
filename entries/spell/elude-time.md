+++
id = "ref/spell/elude-time"
kind = "spell"
title = "Elude Time"
aon = "SpellDisplay.aspx?ItemName=Elude%20Time"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "elude_time", path = "json/spells4.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "218"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 5 },
  { class = "Investigator", level = 5 },
  { class = "Psychic", level = 7 },
]
casting_time = "1 standard action"
components = "V, S, M (powdered diamond, emerald, ruby, and sapphire dust worth 500 gp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "up to 1 minute/level; see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Puts you in temporary suspended animation.", publication = "advanced-players-guide", page = "190" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Alchemist, Investigator\
7: Psychic
Casting time: 1 standard action
Components: V, S, M (powdered diamond, emerald, ruby, and sapphire dust worth 500 gp)
Range: personal
Duration: up to 1 minute/level; see text
Saving throw: none
Spell resistance: no
Target: you
:::

You place yourself in a state of suspended animation, similar to temporal stasis. At the time of
casting, you choose when the stasis will expire, up to the maximum duration of the spell. Until the
duration ends, time ceases to flow for you, and all bodily functions cease. No force or effect can
harm you until the spell expires or is removed, such as by a successful
[dispel magic](ref/spell/dispel-magic) spell.
