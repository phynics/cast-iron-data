+++
id = "ref/spell/sadomasochism"
kind = "spell"
title = "Sadomasochism"
aon = "SpellDisplay.aspx?ItemName=Sadomasochism"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sadomasochism", path = "json/spells8.json" },
]
access = [
  { who = "ref/faith/zon-kuthon", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "239"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["pain"]
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Magus", level = 4 },
  { class = "Oracle", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates, see text"
spell_resistance = "yes"
summary = { text = "Attackers hit you harder but may be demoralized. You hit demoralized foes harder too.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 3: Antipaladin, Cleric, Inquisitor, Oracle, Warpriest\
4: Arcanist, Bloodrager, Magus, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level (D)
Saving throw: Will negates, see text
Spell resistance: yes
Target: you
Descriptors: pain
:::

While subject to this spell, any time you are dealt damage, your attacker must roll damage for the
attack twice and take the higher roll, but the attacker must also succeed at a Will saving throw or
become demoralized for 1 round. Each time you deal damage to a creature demoralized by this spell,
you roll damage twice and take the higher result.

> _This spell is associated with [Zon-Kuthon](ref/faith/zon-kuthon)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
