+++
id = "ref/spell/lightning-lash-bomb-admixture"
kind = "spell"
title = "Lightning Lash Bomb Admixture"
aon = "SpellDisplay.aspx?ItemName=Lightning%20Lash%20Bomb%20Admixture"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lightning_lash_bomb_admixture", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "234"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["electricity"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Investigator", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "special, see below"
spell_resistance = "special, see below"
summary = { text = "Empowers bombs you throw with a ward that deals lightning damage each time those damaged by the bomb move more than 5 feet.", publication = "ultimate-combat", page = "211" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Alchemist, Investigator
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: special, see below
Spell resistance: special, see below
Target: you
Descriptors: electricity
:::

Upon drinking an extract created with this formula, you make a significant change to your magical
reserve that modifies the nature of all bombs you create and throw during this extract's duration.
This effect on your magical reserve has no effect on any discoveries that you use to modify your
bombs, but you can only have one admixture effect (formulae with the word "bomb admixture" in its
title) active at a time. If you drink another bomb admixture, the effects of the former bomb
admixture end and those of the new one become active.

When you throw a bomb and hit a direct target, lashes of electrical energy are released from the
bomb, coalescing on the bomb's direct target and up to three creatures that take damage from the
bomb's splash (alchemist's choice). Those affected by the electricity must succeed at a Reflex
saving throw or take 1d6 points of electrical damage each time they take a move action to move more
than 5 feet for the duration of the effect. This effect does not ignore
[spell resistance](ref/rule/spell-resistance).
