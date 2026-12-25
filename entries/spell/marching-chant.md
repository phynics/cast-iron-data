+++
id = "ref/spell/marching-chant"
kind = "spell"
title = "Marching Chant"
aon = "SpellDisplay.aspx?ItemName=Marching%20Chant"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "marching_chant", path = "json/spells6.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "187"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 minute"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one creature/level" },
]
duration = "concentration"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Allies can hustle without penalty while you sing or chant.", publication = "advanced-class-guide", page = "163" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Bard, Cleric, Oracle, Skald, Warpriest
Casting time: 1 minute
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: concentration
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Targets: one creature/level
:::

You invigorate your allies, who can hustle as long as you continue to sing or chant (which requires
your concentration). This movement counts as a walk (not a hustle) for the purpose of accruing
nonlethal damage and fatigue. You can concentrate on this spell and hustle at the same time.
