+++
id = "ref/spell/heroic-finale"
kind = "spell"
title = "Heroic Finale"
aon = "SpellDisplay.aspx?ItemName=Heroic%20Finale"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "heroic_finale", path = "json/spells5.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "226"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 4 },
  { class = "Skald", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Subject within range of your bardic performance can take an action.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Bard, Skald
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one creature
Subschool: compulsion
Descriptors: mind-affecting
:::

You must have a bardic performance in effect to cast this spell. With a flourish, you immediately
end the performance, and one creature within range affected by your bardic performance can make a
move action or a standard action of their choice.
