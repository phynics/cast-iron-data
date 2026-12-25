+++
id = "ref/spell/blessing-of-luck-and-resolve"
kind = "spell"
title = "Blessing of Luck and Resolve"
aon = "SpellDisplay.aspx?ItemName=Blessing%20of%20Luck%20and%20Resolve"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blessing_of_luck_and_resolve", path = "json/spells2.json" },
]
access = [
  { who = "ref/race/halfling", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "68"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "one living creature touched" },
]
duration = "1 minute/level (d), special see below"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "+2 vs. fear; reroll a failed fear save at +4 once. Fearless targets are immune to fear.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Cleric, Inquisitor, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level (d), special see below
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one living creature touched
Subschool: compulsion
Descriptors: mind-affecting
:::

> _[Halflings](ref/race/halfling) have access to the following spells._

A favored blessing of halfling clerics, this spell grants its target a +2 morale bonus on saving
throws against fear effects. If the target has the fearless racial trait, it is immune to fear
instead. If the target fails a saving throw against fear, it can end the spell as an immediate
action to reroll the save with a +4 morale bonus, and must take the new result, even if it is worse.
