+++
id = "ref/racial-trait/tiefling/alternate-racial-traits/daemon-spawn-grimspawn"
kind = "racial_trait"
title = "Daemon-Spawn (Grimspawn)"
source_ids = ["blood-of-fiends", "inner-sea-races"]
section = ["Races", "Tieflings", "Alternate Heritages"]
tags = ["alternate", "tiefling"]
relations = [
  { kind = "part", target = "ref/race/tiefling", label = "alternate" },
]
[[sources]]
publication = "blood-of-fiends"
page = "19"
[[sources]]
publication = "inner-sea-races"
page = "251"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tiefling", changes = ["ability-scores", "skilled", "spell-like-ability"], gives = { ability_modifiers = { dexterity = 2, intelligence = 2, wisdom = -2 } } },
]
+++

Dreary and pessimistic, grimspawn are so enthralled by death, disease, and dilapidation that they
often dedicate themselves to ending lives from behind the scenes as macabre saboteurs.

**Ancestry:** Daemon

**Typical Alignment:** NE

**Ability Modifiers:** +2 Dex, +2 Int, -2 Wis

**Alternate Skill Modifiers:** Disable Device, Sleight of Hand

**Alternate Spell-Like Ability:** Grimspawn gain _[death knell](ref/spell/death-knell)_ as a
spell-like ability.

Like their daemon ancestors, grimspawn have a great fascination with sickness, decay, and all the
ways mortals can die. However, as mortals themselves, they have no choice but to realize they too
could suffer all the scourges that blight mortal life. As a way of distancing themselves from such
enraging thoughts, grimspawn spend their lives as tourists of disaster, and if unable to find a
preexisting calamity in which to revel, they are happy to lend a hand.

Grimspawn typically appear unhealthy and frail. Though in actuality they are no sicklier than the
average person, grimspawn often display symptoms of various diseases, such as a hacking cough,
feverish body temperature, or unnaturally pale complexion, and all are painfully thin and tend to
look emaciated no matter how much they eat.

Grimspawn often arise in areas beset by disease, famine, civil unrest, or war. So desperate are the
peoples of these lands to replenish their numbers and forget the horrors of the past that the
parents of such sickly seeming children go to extraordinary lengths to keep them alive, ignorant of
their daemonic taint. As their fiendish children reach adulthood, many parents come to regret their
efforts.
