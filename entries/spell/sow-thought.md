+++
id = "ref/spell/sow-thought"
kind = "spell"
title = "Sow Thought"
aon = "SpellDisplay.aspx?ItemName=Sow%20Thought"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sow_thought", path = "json/spells9.json" },
]
access = [
  { who = "ref/race/changeling", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "185"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "permanent"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Plant an idea that the target believes is its own. The target need not act on it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Arcanist, Bard, Mesmerist, Psychic, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: permanent
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Subschool: compulsion
Descriptors: mind-affecting
:::

> _[Changelings](ref/race/changeling) have access to the following spell._

You plant an idea, concept, or suspicion in the mind of the subject. The target genuinely believes
that the idea is his own, but is not required to act upon it. If the idea is contrary to the
target's normal thoughts (such as making a paladin think, "I should murder my friends") the target
may suspect mind-altering magic is at play. The idea must be fairly clear, enough so that it can be
conveyed in one or two sentences. You do not need to share a common language for the spell to
succeed, but without a common language you can only sow the most basic rudimentary ideas.
