+++
id = "ref/racial-trait/tiefling/alternate-racial-traits/devil-spawn-hellspawn"
kind = "racial_trait"
title = "Devil-Spawn (Hellspawn)"
source_ids = ["blood-of-fiends", "inner-sea-races"]
section = ["Races", "Tieflings", "Alternate Heritages"]
tags = ["alternate", "tiefling"]
relations = [
  { kind = "part", target = "ref/race/tiefling", label = "alternate" },
]
[[sources]]
publication = "blood-of-fiends"
page = "21"
[[sources]]
publication = "inner-sea-races"
page = "252"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tiefling", changes = ["ability-scores", "skilled", "spell-like-ability"], gives = { ability_modifiers = { constitution = 2, wisdom = 2, charisma = -2 } } },
]
+++

While often rigid, stubborn, and highly focused on sticking to plans and schedules, hellspawn also
have a rare talent for penetrating others' facades. They know a lie when they hear one, and can
often determine what hidden vice or secret shame motivates another.

**Ancestry:** Devil

**Typical Alignment:** LE

**Ability Modifiers:** +2 Con, +2 Wis, -2 Cha

**Alternate Skill Modifiers:** Diplomacy, Sense Motive

**Alternate Spell-Like Ability:** Hellspawn gain _[pyrotechnics](ref/spell/pyrotechnics)_ as a
spell-like ability.

Though as ambitious and willing to seize opportunities as they come, hellspawn are by far the most
conservative and conformist of all the tiefling heritages. They tend to accept their lot in life and
seldom rebel, instead finding their niches and then quietly accumulating the wealth and power they
crave. Their natural talent for identifying the dark appetites of others often proves useful when
trying to climb the social ladder, and hellspawn usually leave behind trails of ruined careers and
broken lives in their wakes.

Hellspawn come closest to matching the stereotype of what a tiefling "should" look like. Most have
horns, a tail, and eyes with an odd color or unusually shaped pupils.

Cheliax has a substantial contingent of hellspawn living within its borders. While hellspawn are a
despised minority, their ability to make themselves useful has helped them spread throughout
Cheliax's network of client states, especially Isger. Chelish authorities regard hellspawn as
officially expendable and scarcely hesitate to put them up on the auction block, dispersing the
tieflings to any land that tolerates slavery.
