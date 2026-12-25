+++
id = "ref/spell/stunning-finale"
kind = "spell"
title = "Stunning Finale"
aon = "SpellDisplay.aspx?ItemName=Stunning%20Finale"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stunning_finale", path = "json/spells16.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "247"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 5 },
  { class = "Skald", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "up to 3 creatures, no two of which can be more than 30 ft. apart" },
]
duration = "1 round"
saving_throw = "Fortitude partial, see text"
spell_resistance = "yes"
summary = { text = "Stuns 3 creatures for 1 round.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 5: Bard, Skald
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round
Saving throw: Fortitude partial, see text
Spell resistance: yes
Targets: up to 3 creatures, no two of which can be more than 30 ft. apart
Subschool: compulsion
Descriptors: mind-affecting
:::

You must have a bardic performance in effect to cast this spell. With a flourish, you immediately
end your bardic performance, assaulting the senses of the targets with your finale. Each target is
stunned for 1 round. On a successful saving throw, a target is staggered for 1 round.
