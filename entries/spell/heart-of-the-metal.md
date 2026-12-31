+++
id = "ref/spell/heart-of-the-metal"
kind = "spell"
title = "Heart of the Metal"
aon = "SpellDisplay.aspx?ItemName=Heart%20of%20the%20Metal"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "heart_of_the_metal", path = "json/spells5.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "183"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["earth"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a chunk of adamantine worth 100 gp, or a chunk of cold iron or silver worth 20 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one weapon per level" },
]
duration = "1 minute/level (see text)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Enable weapons to overcome DR like adamantine, cold iron, or silver.", publication = "advanced-class-guide", page = "166" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Arcanist, Magus, Occultist, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a chunk of adamantine worth 100 gp, or a chunk of cold iron or silver worth 20 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level (see text)
Saving throw: none
Spell resistance: no
Targets: one weapon per level
Descriptors: earth
:::

You lend the nature of adamantine, cold iron, or silver, depending on which component you used, to
the targeted weapons, with the following effects:

_Adamantine:_ The weapons overcome DR/adamantine and ignore
[hardness](ref/rule/breaking-things#sec-smashing-an-object) less than 20.

_Cold Iron:_ The weapons overcome DR/cold iron.

_Silver:_ The weapons overcome DR/silver.

No other advantages or disadvantages of these metal types apply. For example, a weapon given the
nature of adamantine is not automatically masterwork.

This is able to affect nonmetal weapons. If you grant the target weapons the property of cold iron,
the spell lasts half as long as normal.
