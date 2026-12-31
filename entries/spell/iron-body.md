+++
id = "ref/spell/iron-body"
kind = "spell"
title = "Iron Body"
aon = "SpellDisplay.aspx?ItemName=Iron%20Body"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "iron_body", path = "json/spells6.json" },
]
[[sources]]
publication = "core-rulebook"
page = "302"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Psychic", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a piece of iron from an iron golem, a hero's armor, or a war machine)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Your body becomes living iron.", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 8: Arcanist, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a piece of iron from an iron golem, a hero's armor, or a war machine)
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
:::

This spell transforms your body into living iron, which grants you several powerful resistances and
abilities. You gain [damage reduction](ref/rule/damage-reduction) 15/adamantine. You are immune to
blindness, critical hits, ability score damage, deafness, disease, drowning, electricity, poison,
stunning, and all spells or attacks that affect your physiology or respiration, because you have no
physiology or respiration while this spell is in effect. You take only half damage from acid and
fire. However, you also become vulnerable to all special attacks that affect
[iron golems](ref/monster/golem-iron-golem).

You gain a +6 enhancement bonus to your Strength score, but you take a -6 penalty to Dexterity as
well (to a minimum Dexterity score of 1), and your speed is reduced to half normal. You have an
arcane spell failure chance of 35% and a -6 armor check penalty, just as if you were clad in full
plate armor. You cannot drink (and thus can't use potions) or play wind instruments.

Your unarmed attack deals damage equal to a club sized for you (1d4 for Small characters or 1d6 for
Medium characters), and you are considered armed when making unarmed attacks.

Your weight increases by a factor of 10, causing you to sink in water like a stone. However, you
could survive the lack of air at the bottom of the ocean-at least until the spell duration expires.
