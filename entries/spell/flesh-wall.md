+++
id = "ref/spell/flesh-wall"
kind = "spell"
title = "Flesh Wall"
aon = "SpellDisplay.aspx?ItemName=Flesh%20Wall"
source_ids = ["horror-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "flesh_wall", path = "json/spells4.json" },
]
[[sources]]
publication = "horror-adventures"
page = "117"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["evil"]
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Cleric", level = 6 },
  { class = "Oracle", level = 6 },
  { class = "Shaman", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Spiritualist", level = 5 },
  { class = "Summoner", level = 5 },
  { class = "Unchained Summoner", level = 5 },
  { class = "Warpriest", level = 6 },
  { class = "Witch", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S, DF, M (one corpse for every 5-ft. square of the wall)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "a wall of corpses with an area of up to one 5-ft square/level (S)" },
]
duration = "concentration + 1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Create a wall of zombies.", publication = "horror-adventures", page = "100" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 5: Spiritualist, Summoner, Unchained Summoner\
6: Arcanist, Cleric, Oracle, Shaman, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, DF, M (one corpse for every 5-ft. square of the wall)
Range: medium (100 ft. + 10 ft./level)
Duration: concentration + 1 round/level (D)
Saving throw: none
Spell resistance: no
Effect: a wall of corpses with an area of up to one 5-ft square/level (S)
Descriptors: evil
:::

You animate corpses, forming them into a wall of joined flesh and limbs. The wall inserts itself
into any surrounding nonliving material if its area is sufficient to do so. The wall can't be
created so that it occupies the same space as a creature or another object. The wall must be
vertical, but can be shaped as you see fit.

The wall is considered to be undead. It uses your Will saving throw to resist channel energy.

A flesh wall is 2 feet thick. Each 5-foot square of the wall has 12 hit points and DR 5/slashing. A
section of wall whose hit points drop to 0 is breached. As a move action, you can cause the
fleshwall to constrict, shrinking it by a 5-foot square to fill the hole. Additionally, as a
standard action, you can cause a 5-foot square of the wall to permanently detach, forming a human
zombie under your verbal control (this zombie doesn't count against your normal limit of commanded
undead). The zombie reverts back into a normal corpse when the spell's effect ends. Each 5-foot
square of the wall makes a single slam attack against an adjacent enemy on your turn, as a human
zombie. The squares of the wall threaten their adjacent squares and can even provide flanking.

Creatures can force their way slowly through the wall by making a Strength check as a full-round
action. The DC to move through the wall is equal to 15 + your caster level. A creature that fails
the check is trapped in the wall, takes 3d6 points of crushing damage, and is denied its Dexterity
bonus to AC against the wall's slam attack. The creature can make an attempt to escape the wall on
its next turn.

You can use zombies already under your control as the material components for a flesh wall. However,
they and any other corpses in the wall revert back to inanimate corpses when the spell ends.
