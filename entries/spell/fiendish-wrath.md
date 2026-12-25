+++
id = "ref/spell/fiendish-wrath"
kind = "spell"
title = "Fiendish Wrath"
aon = "SpellDisplay.aspx?ItemName=Fiendish%20Wrath"
source_ids = ["plane-hoppers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fiendish_wrath", path = "json/spells4.json" },
]
access = [
  { who = "ref/race/tiefling", strength = "typical" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "13"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 4 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one willing living creature per 3 levels, no two of which can be more than 30 ft. apart" },
]
duration = "concentration + 1 round/level (D)"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Allies get +2 Str and Con, +1 Will, and can rend. Rend needs two claw or unarmed hits.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 3: Alchemist, Bloodrager, Bard, Investigator, Mesmerist, Skald, Summoner, Unchained Summoner\
4: Arcanist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: medium (100 ft. + 10 ft./level)
Duration: concentration + 1 round/level (D)
Saving throw: none
Spell resistance: yes
Target: one willing living creature per 3 levels, no two of which can be more than 30 ft. apart
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

Each affected creature flies into a combat frenzy. The target gains a +2 morale bonus to Strength
and Constitution, and a +1 morale bonus on Will saves. If an affected creature strikes an enemy with
two claw attacks or two unarmed strikes while in this frenzy, it can use the rend ability, dealing
an additional amount of damage equal to its claw or unarmed strike damage plus 1-1/2 times its
Strength bonus.
