+++
id = "ref/spell/unwitting-ally"
kind = "spell"
title = "Unwitting Ally"
aon = "SpellDisplay.aspx?ItemName=Unwitting%20Ally"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unwitting_ally", path = "json/spells11.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "253"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["charm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 0 },
  { class = "Mesmerist", level = 0 },
  { class = "Psychic", level = 1 },
  { class = "Skald", level = 0 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Subject is considered ally for 1 round.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 0: Bard, Mesmerist, Skald\
1: Psychic
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round
Saving throw: Will negates
Spell resistance: yes
Target: one living creature
Subschool: charm
Descriptors: mind-affecting
:::

You befuddle the target's mind. The target has difficulty telling friend from foe for a short period
of time. The subject is considered your ally and not your enemies' ally while determining flanking.
The subject takes no other hostile action against your enemies due to this spell's effect.
