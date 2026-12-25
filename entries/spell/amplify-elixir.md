+++
id = "ref/spell/amplify-elixir"
kind = "spell"
title = "Amplify Elixir"
aon = "SpellDisplay.aspx?ItemName=Amplify%20Elixir"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "amplify_elixir", path = "json/spells.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "201"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Investigator", level = 3 },
]
casting_time = "1 standard action"
components = "S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Empowers or extends the effects of any potion or elixir.", publication = "advanced-players-guide", page = "190" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Investigator
Casting time: 1 standard action
Components: S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

This extract greatly enhances the effects of any potion or elixir you consume. For the duration of
this extract, any potion or elixir you consume is treated as if it were empowered. Increase all
variable numeric effects of the potion or elixir by half. If the potion or elixir does not have any
variable numeric effects, it is instead treated as if it were extended (double the duration of the
potion or elixir). If the potion or elixir does not have any variable numeric effects, or has an
instantaneous duration, amplify elixir has no effect. Amplify elixir affects oils that target you,
but it has no effect on oils that target your equipment.
