+++
id = "ref/spell/pouncing-fury"
kind = "spell"
title = "Pouncing Fury"
aon = "SpellDisplay.aspx?ItemName=Pouncing%20Fury"
source_ids = ["ultimate-wilderness", "blood-of-the-beast"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "pouncing_fury", path = "json/spells14.json" },
]
access = [
  { who = "ref/race/catfolk", strength = "common" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "233"
[[sources]]
publication = "blood-of-the-beast"
page = "7"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Make a full attack with your claws after a charge.", publication = "ultimate-wilderness", page = "222" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Arcanist, Bloodrager, Druid, Hunter, Investigator, Magus, Ranger, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

> _The following spell was created by [catfolk](ref/race/catfolk) and make use of their clawed
> hands._

When you charge, you can make a full attack at the end of that charge, but only with claw attacks
you have, and you can make only one attack per claw. If you have abilities that grant bonuses on
damage rolls or that apply other special effects to charge attacks, only the first claw attack
benefits from these bonuses. When you make a claw attack as an attack of opportunity, you can expend
one additional use of your attacks of opportunity to make an additional claw attack against the
target that provoked the attack.
