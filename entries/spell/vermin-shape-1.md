+++
id = "ref/spell/vermin-shape-1"
kind = "spell"
title = "Vermin Shape I"
aon = "SpellDisplay.aspx?ItemName=Vermin%20Shape%20I"
source_ids = ["ultimate-magic", "book-of-the-damned-volume-2-lords-of-chaos", "inner-sea-world-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vermin_shape_1", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "246"
[[sources]]
publication = "book-of-the-damned-volume-2-lords-of-chaos"
page = "48"
[[sources]]
publication = "inner-sea-world-guide"
page = "297"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Investigator", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Red Mantis Assassin", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a piece of the creature whose form you plan to assume)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Take the form and some of the powers of a Small or Medium vermin.", publication = "ultimate-magic", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Druid, Hunter, Witch\
4: Alchemist, Arcanist, Bloodrager, Investigator, Magus, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a piece of the creature whose form you plan to assume)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
Subschool: polymorph
:::

When you cast this spell, you assume the form of any Small or Medium creature of the vermin type. If
the form you assume has any of the following abilities, you gain the listed ability: climb 30 feet,
fly 30 feet (average maneuverability), swim 30 feet, [darkvision](ref/rule/darkvision) 60 feet,
[low-light vision](ref/rule/low-light-vision), scent, and lunge. You don't gain full immunity to
mind-affecting effects, but you do gain a +2 resistance bonus on all saving throws against such
effects.

_Small vermin:_ If you take the form of a Small vermin, you gain a +2 size bonus to your Dexterity
and a +2 natural armor bonus.

_Medium vermin:_ If you take the form of a Medium vermin, you gain a +2 size bonus to your Strength
and a +3 natural armor bonus.
