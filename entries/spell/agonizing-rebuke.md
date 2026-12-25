+++
id = "ref/spell/agonizing-rebuke"
kind = "spell"
title = "Agonizing Rebuke"
aon = "SpellDisplay.aspx?ItemName=Agonizing%20Rebuke"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "agonizing_rebuke", path = "json/spells.json" },
]
access = [
  { who = "ref/race/hobgoblin", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "125"

[fields]
kind = "spell"
school = "illusion"
subschools = ["phantasm"]
descriptors = ["emotion", "mind-affecting", "pain"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Foe takes 2d6 nonlethal when it acts to harm you. Harmful spells aimed at you count.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Antipaladin\
3: Cleric, Inquisitor, Mesmerist, Oracle, Psychic, Warpriest, Witch
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one living creature
Subschool: phantasm
Descriptors: emotion, mind-affecting, pain
:::

> _[Hobgoblins](ref/race/hobgoblin) have access to the following spell._

With a word and a gesture, you instill such apprehension in your target that the thought of
attacking you causes it mental distress and pain. Each time the target makes an attack against you,
targets you with a harmful spell, or otherwise takes and action that would harm you, it takes 2d6
points of nonlethal damage.
