+++
id = "ref/spell/aura-of-greater-courage"
kind = "spell"
title = "Aura of Greater Courage"
aon = "SpellDisplay.aspx?ItemName=Aura%20of%20Greater%20Courage"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aura_of_greater_courage", path = "json/spells.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "204"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["emotion"]
levels = [
  { class = "Paladin", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Area", value = "10-ft.-radius emanation centered on you" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Increases strength of a paladin's aura of courage.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 2: Paladin
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Area: 10-ft.-radius emanation centered on you
Descriptors: emotion
:::

When you cast this spell you strengthen your paladin's aura of courage. Until the end of its
duration, all allies within that aura are immune to fear (magical or otherwise). If you do not have
the aura of courage class feature, aura of greater courage has no effect.
