+++
id = "ref/spell/cacophonous-call"
kind = "spell"
title = "Cacophonous Call"
aon = "SpellDisplay.aspx?ItemName=Cacophonous%20Call"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cacophonous_call", path = "json/spells2.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "208"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 2 },
  { class = "Skald", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a scrap of sheet music)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Nauseates target.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Bard, Skald
Casting time: 1 standard action
Components: V, S, M (a scrap of sheet music)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: mind-affecting
:::

You fill your target's mind with a blaring cacophony of discordant sounds, making it hard for the
target to act and concentrate. The creature gains the nauseated condition for the duration of the
spell if it fails its Will save.
