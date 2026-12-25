+++
id = "ref/spell/knights-calling"
kind = "spell"
title = "Knight's Calling"
aon = "SpellDisplay.aspx?ItemName=Knight%27s%20Calling"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "knights_calling", path = "json/spells6.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "230"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Paladin", level = 1 },
]
casting_time = "1 standard action"
components = "V, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Forces target to move toward you and fight you.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Paladin
Casting time: 1 standard action
Components: V, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: mind-affecting
:::

You compel an enemy to come and fight you. On its turn, the target moves its speed toward you,
avoiding any other dangers along its path (including any movement that would provoke attacks of
opportunity). The target may do nothing but move on its turn. If the target ends its move adjacent
to you, you can make an attack of opportunity against the target.
