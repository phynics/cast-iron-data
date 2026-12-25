+++
id = "ref/spell/peasant-armaments"
kind = "spell"
title = "Peasant Armaments"
aon = "SpellDisplay.aspx?ItemName=Peasant%20Armaments"
source_ids = ["pathfinder-68-the-shackled-hut"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "peasant_armaments", path = "json/spells7.json" },
]
access = [
  { who = "ref/faith/milani", strength = "typical" },
]
[[sources]]
publication = "pathfinder-68-the-shackled-hut"
page = "69"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "1 improvised weapon/level" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates (harmless) (object)"
spell_resistance = "yes (harmless) (object)"
summary = { text = "Improvised weapons count as simple or martial ones. The weapons look no different.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Cleric, Hunter, Inquisitor, Oracle, Ranger, Red Mantis Assassin, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 minute/level (D)
Saving throw: Will negates (harmless) (object)
Spell resistance: yes (harmless) (object)
Target: 1 improvised weapon/level
:::

> _Priests of [Milani](ref/faith/milani) have access to the following spell._

You transform one or more improvised weapons into equivalent simple or martial weapons. The bearer
of such a weapon can wield it with proficiency (no penalty for using an improvised weapon or not
having the required proficiency). This does not alter the weapon's shape or appearance in any way.
For example, if cast on a chair leg, butter knife, and pitchfork, the weapons function as a club,
dagger, and trident, respectively, and anyone who wields them does so without a nonproficiency
penalty, but the weapons look no different than they were before the spell.

The spell has no effect on items that are not improvised weapons. For example, if cast on a short
sword, it does not grant proficiency to anyone wielding it.
