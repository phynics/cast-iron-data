+++
id = "ref/spell/rain-of-arrows"
kind = "spell"
title = "Rain of Arrows"
aon = "SpellDisplay.aspx?ItemName=Rain%20of%20Arrows"
source_ids = ["ranged-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rain_of_arrows", path = "json/spells8.json" },
]
[[sources]]
publication = "ranged-tactics-toolbox"
page = "31"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V, S, M (a quiver full of 20 arrows worth 1 gp)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Effect", value = "15-ft.-radius cloud of arrows" },
]
duration = "instantaneous"
saving_throw = "Reflex half"
spell_resistance = "no"
summary = { text = "Arrows deal 1d6/level (max 20d6) in a 15-ft. radius. Arrows match the material used.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 8: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a quiver full of 20 arrows worth 1 gp)
Range: long (400 ft. + 40 ft./level)
Duration: instantaneous
Saving throw: Reflex half
Spell resistance: no
Effect: 15-ft.-radius cloud of arrows
Subschool: creation
:::

You point your finger and conjure a cloud of magical arrows that rain down on any creatures and
objects in the indicated area. You must have line of sight to the intended area. The arrows deal 1d6
points of piercing damage per caster level (maximum 20d6) to each creature and object in a 15-foot
radius centered on the targeted square or intersection.

If the arrows used as a material component are all made of the same material (such as cold iron),
the arrows created by the spell are also made of that material.
