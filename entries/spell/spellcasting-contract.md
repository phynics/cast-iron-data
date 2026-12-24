+++
id = "ref/spell/spellcasting-contract"
kind = "spell"
title = "Spellcasting Contract"
aon = "SpellDisplay.aspx?ItemName=Spellcasting%20Contract"
source_ids = ["pathfinder-29-mother-of-flies"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "spellcasting_contract", path = "json/spells9.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/spellcasting-contract-lesser" },
]
[[sources]]
publication = "pathfinder-29-mother-of-flies"
page = "68"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Cleric", level = 7 },
  { class = "Oracle", level = 7 },
]
casting_time = "10 minutes"
components = "V, S, F (a written contract)"
range = "touch"
effects = [
  { label = "Target", value = "willing creature touched; see text" },
]
duration = "permanent until contractually terminated"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 7: Cleric, Oracle
Casting time: 10 minutes
Components: V, S, F (a written contract)
Range: touch
Duration: permanent until contractually terminated
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: willing creature touched; see text
:::

### Spellcasting Contract

This spell functions like [lesser spellcasting contract](ref/spell/spellcasting-contract-lesser),
except if the target has 9 HD or more, you can imbue him with one or two 2nd-level spells and one
3rd-level spell.
