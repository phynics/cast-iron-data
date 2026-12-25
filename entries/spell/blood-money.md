+++
id = "ref/spell/blood-money"
kind = "spell"
title = "Blood Money"
aon = "SpellDisplay.aspx?ItemName=Blood%20Money"
source_ids = ["rise-of-the-runelords-anniversary-edition", "pathfinder-5-sins-of-the-saviors"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blood_money", path = "json/spells2.json" },
]
[[sources]]
publication = "rise-of-the-runelords-anniversary-edition"
page = "418"
[[sources]]
publication = "pathfinder-5-sins-of-the-saviors"
page = "59"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 swift action"
components = "V, S"
range = "0 ft."
effects = [
  { label = "Effect", value = "1 material component" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Turn your blood into a spell's material component. Costs 1d6 damage, plus Str damage if costly.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Magus, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 swift action
Components: V, S
Range: 0 ft.
Duration: instantaneous
Saving throw: none
Spell resistance: no
Effect: 1 material component
:::

You cast blood money just before casting another spell. As part of this spell's casting, you must
cut one of your hands, releasing a stream of blood that causes you to take 1d6 points of damage.
When you cast another spell in that same round, your blood transforms into one material component of
your choice required by that second spell. Even valuable components worth more than 1 gp can be
created, but creating such material components requires an additional cost of 1 point of Strength
damage, plus a further point of damage for every full 500 gp of the component's value (so a
component worth 500 to 999 gp costs a total of 2 points, 1,000 to 1,500 costs 3, etc.). You cannot
create magic items with blood money.

For example, a sorcerer with the spell stoneskin prepared could cast blood money to create the 250
gp worth of diamond dust required by that spell, taking 1d6 points of damage and 1 point of Strength
damage in the process.

Material components created by blood money transform back into blood at the end of the round if they
have not been used as a material component. Spellcasters who do not have blood cannot cast blood
money, and those who are immune to Strength damage (such as undead spellcasters) cannot use blood
money to create valuable material components.
