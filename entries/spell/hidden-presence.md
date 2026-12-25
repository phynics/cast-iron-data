+++
id = "ref/spell/hidden-presence"
kind = "spell"
title = "Hidden Presence"
aon = "SpellDisplay.aspx?ItemName=Hidden%20Presence"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hidden_presence", path = "json/spells5.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "216"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (eye drops made with extract of poppy)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "up to one creature per 3 caster levels" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Prevent creatures from noticing your presence.", publication = "ultimate-intrigue", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Arcanist, Bard, Inquisitor, Mesmerist, Psychic, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (eye drops made with extract of poppy)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: up to one creature per 3 caster levels
Subschool: compulsion
Descriptors: mind-affecting
:::

You prevent the targets from having conscious awareness of your presence. You make yourself
completely undetectable to the subjects by erasing all awareness of your presence from their minds.
The targets can't see, hear, smell, feel, or taste you, including with extraordinary or supernatural
senses such as [blindsense](ref/rule/blindsight-and-blindsense), blindsight, scent, or
[tremorsense](ref/umr/tremorsense). They can't pinpoint your location by any means, including detect
spells.

The targets remain unaware of your actions, provided you don't make any attacks or cause any obvious
or directly threatening changes in the targets' environment. If you attack any of the target
creatures, the effect ends. If you take an action that creates a sustained and obvious change in the
target's environment - for example, attacking a creature other than a target or moving a sizeable or
attended object the target can see - the target immediately receives a new saving throw.
