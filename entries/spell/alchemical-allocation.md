+++
id = "ref/spell/alchemical-allocation"
kind = "spell"
title = "Alchemical Allocation"
aon = "SpellDisplay.aspx?ItemName=Alchemical%20Allocation"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "alchemical_allocation", path = "json/spells.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "201"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Investigator", level = 2 },
]
casting_time = "1 standard action"
components = "S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Gain potion's benefits without consuming it.", publication = "advanced-players-guide", page = "190" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Investigator
Casting time: 1 standard action
Components: S
Range: personal
Duration: 1 round
Saving throw: none
Spell resistance: no
Target: you
:::

This extract causes a pale aura to emanate from your mouth. If you consume a potion or elixir on the
round following the consumption of this extract, you can spit it back into its container as a free
action. You gain all the benefits of the potion or elixir, but it is not consumed. You can only gain
the benefits of one potion or elixir in this way per use of this extract.
