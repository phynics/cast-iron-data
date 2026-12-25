+++
id = "ref/spell/illusion-of-calm"
kind = "spell"
title = "Illusion of Calm"
aon = "SpellDisplay.aspx?ItemName=Illusion%20of%20Calm"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "illusion_of_calm", path = "json/spells14.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "231"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
levels = [
  { class = "Alchemist", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Investigator", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "Will disbelieve (on hit, see below)"
spell_resistance = "no"
summary = { text = "You appear to be standing still, even when you take some actions.", publication = "ultimate-combat", page = "210" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Alchemist, Arcanist, Investigator, Magus, Mesmerist, Occultist, Psychic, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level
Saving throw: Will disbelieve (on hit, see below)
Spell resistance: no
Target: you
Subschool: figment
:::

When casting this spell, you create an illusory double that takes the same space of you. That double
makes it look like you are standing still, even when you are not. While under the effects of this
spell, you do not provoke attacks of opportunity when you cast a spell, make a ranged attack with a
thrown weapon, or move out of your first square during a move action. It does not hide ranged
attacks made with any type of projectile weapon.

When a creature hits you with an attack of any type, it gains a saving throw to disbelieve the
figment. On a successful saving throw, it successfully disbelieves and the spell's effect ends for
that creature.
