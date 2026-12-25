+++
id = "ref/spell/numerological-resistance"
kind = "spell"
title = "Numerological Resistance"
aon = "SpellDisplay.aspx?ItemName=Numerological%20Resistance"
source_ids = ["occult-mysteries"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "numerological_resistance", path = "json/spells7.json" },
]
[[sources]]
publication = "occult-mysteries"
page = "51"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "see text" },
]
duration = "see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Roll 5d8 to shape energy resistance for allies. Dice also set targets and rounds.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: see text
Saving throw: none
Spell resistance: no
Target: see text
:::

Numerological resistance allows numerologists to use the Path of Numbers to grant their allies
resilience in the face of elemental dangers. Roll 5d8; this is your dice pool. You will use each die
in the pool exactly once to customize numerological resistance.

Choose one of the dice, and match its result to the appropriate value in the first column of the
[Eight Basic Energies table](ref/rule/mathematical-spellcasting) to determine the type of energy to
which numerological resistance grants resistance. Next, allocate one of the dice to represent the
number of creatures you can affect with numerological resistance (including yourself). All of these
creatures must be within the spell's range. Then allocate one of the dice to represent the number of
rounds numerological resistance lasts. Finally, sum the remaining two dice. This is the number of
points of resistance that numerological resistance grants.
