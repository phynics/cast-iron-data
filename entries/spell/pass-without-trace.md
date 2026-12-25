+++
id = "ref/spell/pass-without-trace"
kind = "spell"
title = "Pass without Trace"
aon = "SpellDisplay.aspx?ItemName=Pass%20without%20Trace"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "pass_without_trace", path = "json/spells7.json" },
]
[[sources]]
publication = "core-rulebook"
page = "318"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Targets", value = "one creature/level touched" },
]
duration = "1 hour/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "One subject/level leaves no tracks.", publication = "core-rulebook", page = "229" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Druid, Hunter, Occultist, Ranger, Shaman
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 hour/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Targets: one creature/level touched
:::

The subject or subjects of this spell do not leave footprints or a scent trail while moving.
Tracking the subjects is impossible by nonmagical means.
