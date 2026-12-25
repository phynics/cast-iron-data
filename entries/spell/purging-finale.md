+++
id = "ref/spell/purging-finale"
kind = "spell"
title = "Purging Finale"
aon = "SpellDisplay.aspx?ItemName=Purging%20Finale"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "purging_finale", path = "json/spells15.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "237"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Bard", level = 3 },
  { class = "Skald", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Removes one negative effect.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Bard, Skald
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one living creature
Subschool: healing
:::

You must have a bardic performance in effect to cast this spell. With a flourish, you immediately
end your bardic performance, removing one of the following conditions on a creature within range
affected by your bardic performance: cowering, dazzled, exhausted, paralyzed, shaken, or stunned.
