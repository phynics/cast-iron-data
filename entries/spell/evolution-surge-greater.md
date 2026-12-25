+++
id = "ref/spell/evolution-surge-greater"
kind = "spell"
title = "Greater Evolution Surge"
aon = "SpellDisplay.aspx?ItemName=Evolution%20Surge%2C%20Greater"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "evolution_surge_greater", path = "json/spells4.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/evolution-surge-lesser" },
]
[[sources]]
publication = "advanced-players-guide"
page = "220"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Summoner", level = 4 },
  { class = "Unchained Summoner", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a chameleon scale)"
range = "touch"
effects = [
  { label = "Target", value = "your eidolon" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Grants eidolon two evolutions with a total of 6 evolution points.", publication = "advanced-players-guide", page = "199" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Summoner, Unchained Summoner
Casting time: 1 standard action
Components: V, S, M (a chameleon scale)
Range: touch
Target: your eidolon
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: no
:::

### Greater Evolution Surge

This spell functions as [lesser evolution surge](ref/spell/evolution-surge-lesser), except that you
can grant any two evolutions whose total cost does not exceed 6 evolution points.
