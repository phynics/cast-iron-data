+++
id = "ref/spell/cowards-lament"
kind = "spell"
title = "Coward's Lament"
aon = "SpellDisplay.aspx?ItemName=Coward%27s%20Lament"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cowards_lament", path = "json/spells12.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "212"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Inquisitor", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round/level (D)"
saving_throw = "Will partial"
spell_resistance = "yes"
summary = { text = "If subject doesn't attack you it receives a penalty.", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Inquisitor
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: Will partial
Spell resistance: yes
Target: one living creature
Subschool: compulsion
Descriptors: mind-affecting
:::

You compel an opponent to face you in combat, or suffer for its cowardice. Each round that the
target fails to attack you in melee, it receives a cumulative -1 penalty to its Armor Class, attack
rolls, and saving throws (maximum penalty -5). Each round at the end of its turn, the target may
attempt a Will saving throw to prevent the penalties from increasing for that round. All penalties
reset to zero when the target attacks you in melee, but increase again if it stops attacking. If the
target is prevented from attacking you by physical restraint, magic, or impassable terrain, the
penalties do not increase. If you move away from the target, the spell ends.
