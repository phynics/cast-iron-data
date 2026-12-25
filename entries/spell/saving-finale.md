+++
id = "ref/spell/saving-finale"
kind = "spell"
title = "Saving Finale"
aon = "SpellDisplay.aspx?ItemName=Saving%20Finale"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "saving_finale", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "241"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 1 },
  { class = "Skald", level = 1 },
]
casting_time = "1 immediate action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Subject rerolls failed saving throw.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 1: Bard, Skald
Casting time: 1 immediate action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one living creature
Descriptors: mind-affecting
:::

You must have a bardic performance in effect to cast this spell. With a flourish, you can
immediately end your bardic performance when a creature within range affected by your bardic
performance fails a saving throw, allowing the subject to immediately reroll the failed saving
throw.
