+++
id = "ref/spell/passing-fancy"
kind = "spell"
title = "Passing Fancy"
aon = "SpellDisplay.aspx?ItemName=Passing%20Fancy"
source_ids = ["spymasters-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "passing_fancy", path = "json/spells7.json" },
]
access = [
  { name = "Lion Blades", strength = "common" },
  { name = "Minkai", strength = "common" },
]
[[sources]]
publication = "spymasters-handbook"
page = "29"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "4d4 rounds (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target becomes obsessed with a topic you choose. Onlookers can hardly tell.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Arcanist, Bard, Mesmerist, Psychic, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 4d4 rounds (D)
Saving throw: Will negates
Spell resistance: yes
Target: one living creature
Subschool: compulsion
Descriptors: mind-affecting
:::

Taldor's infamous Lion Blades imported this spell from the ninja clans of Minkai, and both groups
use it to great effect when maneuvering among the shallow upper classes. When you cast the spell,
you dictate one specific topic or recent event and instill a magical obsession with that subject
within the target. An affected creature becomes fascinated by the topic, and becomes completely
focused on discussing the event with anyone nearby, possibly wandering off or distracting unaffected
creatures. Passing fancy has no effect on a creature with an Intelligence of 2 or less.

Because the target talks and interacts with its usual cadence, onlookers take a -10 penalty on Sense
Motive checks to notice that anything is amiss with the target's behavior.
