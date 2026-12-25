+++
id = "ref/spell/bladed-dash"
kind = "spell"
title = "Bladed Dash"
aon = "SpellDisplay.aspx?ItemName=Bladed%20Dash"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bladed_dash", path = "json/spells12.json" },
]
[[sources]]
publication = "inner-sea-magic"
page = "52"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bard", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Skald", level = 2 },
]
casting_time = "1 standard action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Dash 30 ft. and make one melee attack on the way. Attack adds Int or Cha modifier.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Bard, Magus, Skald
Casting time: 1 standard action
Components: V
Range: personal
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: you
:::

Both Quantium and Jalmeray claim that this spell was born in their arcane universities. Regardless
of the spell's origin, it quickly spread throughout the Inner Sea and beyond as spellcasting
sword-fighters learned of its existence.

When you cast this spell, you immediately move up to 30 feet in a straight line any direction,
momentarily leaving a multi-hued cascade of images behind you. This movement does not provoke
attacks of opportunity. You may make a single melee attack at your highest base attack bonus against
any one creature you are adjacent to at any point along this 30 feet. You gain a circumstance bonus
on your attack roll equal to your Intelligence or Charisma modifier, whichever is higher. You must
end the bonus movement granted by this spell in an unoccupied square. If no such space is available
along the trajectory, the spell fails. Despite the name, the spell works with any melee weapon.
