+++
id = "ref/racial-trait/aasimar/alternate-racial-traits/archon-blooded-lawbringers"
kind = "racial_trait"
title = "Archon-Blooded (Lawbringers)"
source_ids = ["blood-of-angels", "inner-sea-races"]
section = ["Races", "Aasimars", "Alternate Heritages"]
tags = ["alternate", "aasimar"]
relations = [
  { kind = "part", target = "ref/race/aasimar", label = "alternate" },
]
[[sources]]
publication = "blood-of-angels"
page = "22"
[[sources]]
publication = "inner-sea-races"
page = "239"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/aasimar", changes = ["ability-scores", "skilled", "spell-like-ability"], gives = { ability_modifiers = { constitution = 2, wisdom = 2 } } },
]
+++

Lawbringers are champions of justice and of doling out punishment to the wicked, and often believe
chaos is the cause of all mortal suffering.

**Ancestry:** Archon

**Typical Alignment:** LG

**Ability Modifiers:** +2 Con, +2 Wis

**Alternate Skill Modifiers:** Intimidate, Sense Motive

**Alternate Spell-Like Ability:** Lawbringers gain _[continual flame](ref/spell/continual-flame)_ as
a spell-like ability.

Lawbringers reflect the patience of their archon ancestors in their daily lives; they understand the
need for rules and routines, and use their inherent discipline to train in their chosen field as
they seek to do good. They develop their talents faster than most of their peers and show
exceptional skill at whatever they focus their attention on.

Lawbringers feel most comfortable in regions where a clear hierarchy and system of justice exists,
preferably alongside good people and honest rulers. Many archon-blooded aasimars can be found in
Andoran, Lastwall, Mendev, and Molthune; lawbringers in Mendev are often paladins or crusaders who
use their homes as a place to rest between excursions into the Worldwound.

Evil kingdoms that use tyranny and repression to keep their people in line infuriate lawbringers.
Aasimars can thus be found in Cheliax, Geb, and Nidal, conducting organized resistances that seek to
find the most legitimate and least destructive ways to neutralize the nations' tyrannical
governments.
