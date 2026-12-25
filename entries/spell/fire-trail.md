+++
id = "ref/spell/fire-trail"
kind = "spell"
title = "Fire Trail"
aon = "SpellDisplay.aspx?ItemName=Fire%20Trail"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fire_trail", path = "json/spells4.json" },
]
access = [
  { who = "ref/race/goblin", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "119"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["fire"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Effect", value = "trail of flame that follows the caster's movements; see text" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Your movement leaves fire: 1d6 + 1/level (max +10). Each trail burns for 1 round.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Arcanist, Bloodrager, Investigator, Magus, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: yes
Effect: trail of flame that follows the caster's movements; see text
Descriptors: fire
:::

> _[Goblins](ref/race/goblin) have access to the following spell._

When you cast this spell, flammable liquid oozes from your pores, dripping onto the ground and
spontaneously combusting. The flame does not harm you. During this spell's duration, each time you
leave your space, you create a trail of fire that burns within the spaces you move through for 1
round before it burns out. You can leave up to 60 feet of flame trail each round, assuming you are
Small or Medium. If you are larger than Medium, the maximum trail length is reduced based on your
size. If you are Large, you can leave a trail up to 30 feet long (and 10 feet wide), and if you are
Huge, you can leave a trail up to 15 feet long (and 15 feet wide); even larger casters can only
leave a trail up to 10 feet long (and as wide as your space) each round. You choose where to leave a
flame trail.

Creatures that start their turn adjacent to the flame trail take 1d6 points of fire damage.
Creatures that start their turn within the flame trail or that enter an area of flame take a number
of points of fire damage equal to 1d6 + 1 per caster level (maximum +10). If a creature moves into
an area of the flame trail multiple times in a round, it takes this damage each time it enters the
area of the flame trail. Flammable objects in or adjacent to the fire trail catch fire.
