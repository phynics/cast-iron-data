+++
id = "ref/spell/ghoul-hunger"
kind = "spell"
title = "Ghoul Hunger"
aon = "SpellDisplay.aspx?ItemName=Ghoul%20Hunger"
source_ids = ["inner-sea-gods", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ghoul_hunger", path = "json/spells13.json" },
]
access = [
  { who = "ref/faith/urgathoa", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "234"
[[sources]]
publication = "gods-and-magic"
page = "41"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["evil", "mind-affecting"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one humanoid creature" },
]
duration = "1 round/level; see text"
saving_throw = "Will negates, see text"
spell_resistance = "yes"
summary = { text = "Humanoid stops to eat a helpless or dead humanoid. A new save each round ends it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 2: Antipaladin, Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level; see text
Saving throw: Will negates, see text
Spell resistance: yes
Target: one humanoid creature
Descriptors: evil, mind-affecting
:::

You awaken an unnatural hunger in the target, compelling it to fall upon a nearby helpless or dead
humanoid creature and begin eating its flesh. The target defends itself normally but takes no other
actions while eating. The target does not take extraordinary risks to satisfy this urge (it wouldn't
jump over a pit or swim through lava to reach a suitable victim). If the target can't fulfill this
urge on its next turn, the spell fails. Each round on its turn, the target can attempt a new saving
throw to end the effect.

> _This spell is associated with [Urgathoa](ref/faith/urgathoa)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
