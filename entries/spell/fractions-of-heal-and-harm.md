+++
id = "ref/spell/fractions-of-heal-and-harm"
kind = "spell"
title = "Fractions of Heal and Harm"
aon = "SpellDisplay.aspx?ItemName=Fractions%20of%20Heal%20and%20Harm"
source_ids = ["inner-sea-gods", "pathfinder-41-the-thousand-fangs-below"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fractions_of_heal_and_harm", path = "json/spells13.json" },
]
access = [
  { who = "ref/faith/nethys", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "234"
[[sources]]
publication = "pathfinder-41-the-thousand-fangs-below"
page = "73"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 swift action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Next area damage spell heals you with 1/4 of it. Spell must be 3rd level or lower.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Arcanist, Bloodrager, Bard, Cleric, Oracle, Red Mantis Assassin, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 swift action
Components: V, S
Range: personal
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: you
:::

This spell channels a portion of the next spell you cast into magic that heals you. The next
instantaneous area damage spell of 3rd level or lower that you cast deals only 75% of its damage,
but heals you of a number of hit points equal to the remaining 25% of the spell's damage. For
example, if you cast this spell and followed it with a fireball that would normally deal 40 hit
points of damage, the fireball instead deals 30 hit points of damage and heals you of 10 hit points
of damage. The spell affected by this spell must be cast before the end of your next turn. This
spell has no effect on spells that do not deal damage or spells higher than 3rd level. This healing
is treated as if you had been affected by a cure or inflict spell (whichever would heal you), and is
treated as the same spell level as the area-affecting spell for the purpose of effects that relate
to the spell level of cure or inflict spells.

> _This spell is associated with [Nethys](ref/faith/nethys)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
