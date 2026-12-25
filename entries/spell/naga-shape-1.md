+++
id = "ref/spell/naga-shape-1"
kind = "spell"
title = "Naga Shape I"
aon = "SpellDisplay.aspx?ItemName=Naga%20Shape%20I"
source_ids = ["blood-of-the-beast"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "naga_shape_1", path = "json/spells7.json" },
]
access = [
  { who = "ref/race/nagaji", strength = "common" },
]
[[sources]]
publication = "blood-of-the-beast"
page = "19"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Investigator", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a piece of the creature whose form you want to assume)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Become a Large naga: +4 Str and +4 natural armor. Also gain naga movement and senses.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Alchemist, Arcanist, Bloodrager, Investigator, Magus, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a piece of the creature whose form you want to assume)
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: polymorph
:::

> _The following spells are the result of generations of [nagaji](ref/race/nagaji) tradition, but
> spellcasters from elsewhere in Tian Xia have begun to learn these techniques and spread them
> further._

Whenever you cast this spell, you can assume the form of any type of Large naga (including most
nagas, but not royal nagas), though not the form of a specific individual. In effect, you transform
into a Large serpent, gaining a +4 size bonus to your Strength, a -2 penalty to your Dexterity, and
a +4 natural armor bonus. Unlike with beast shape II, however, you keep your own head when using
this spell and can cast spells with verbal and somatic components, even though the naga form doesn't
have hands.

If the form you assume has any of the following abilities, you gain the listed ability: climb 60
feet, fly 60 feet (good maneuverability), swim 60 feet, [darkvision](ref/rule/darkvision) 60 feet,
[low-light vision](ref/rule/low-light-vision), and scent.
