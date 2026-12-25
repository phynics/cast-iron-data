+++
id = "ref/spell/prehensile-pilfer"
kind = "spell"
title = "Prehensile Pilfer"
aon = "SpellDisplay.aspx?ItemName=Prehensile%20Pilfer"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "prehensile_pilfer", path = "json/spells14.json" },
]
access = [
  { who = "ref/race/vanara", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "207"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 round/level (D)"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Prehensile tail can steal or dirty trick swiftly. Needs a full-attack action.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Arcanist, Bard, Investigator, Magus, Red Mantis Assassin, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 round/level (D)
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

> _[Vanaras](ref/race/vanara) have access to the following spell._

The target's tail moves and acts more quickly, almost with a mind of its own. When making a
full-attack action, the target may use its tail to make a dirty trick or steal combat maneuver as a
swift action. For the purpose of this attack, the target's tail is a natural weapon with a reach of
5 feet. This spell has no effect on creatures lacking a prehensile tail. If the target already has
an extra attack from haste or a similar effect, this spell only allows the tail to make dirty trick
and steal combat maneuvers, but does not grant an extra attack.
