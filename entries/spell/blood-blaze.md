+++
id = "ref/spell/blood-blaze"
kind = "spell"
title = "Blood Blaze"
aon = "SpellDisplay.aspx?ItemName=Blood%20Blaze"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blood_blaze", path = "json/spells2.json" },
]
access = [
  { who = "ref/race/orc", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "143"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["fire"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Antipaladin", level = 1 },
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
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
summary = { text = "Wounds in 5-ft. aura spray burning blood: 1d6. Needs 5+ piercing, slash or bleed damage.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Antipaladin\
2: Alchemist, Arcanist, Bloodrager, Cleric, Investigator, Magus, Oracle, Psychic, Red Mantis Assassin, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 round/level (D)
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Descriptors: fire
:::

> _[Orcs](ref/race/orc) have access to the following spell._

The target gains a 5-foot-radius aura that causes the blood of creatures in that area to ignite upon
contact with air. Any creature (including the spell's target) within the aura that takes at least 5
points of piercing, slashing, or bleed damage from a single attack automatically creates a spray of
burning blood. The spray strikes a creature in a randomly determined square adjacent to the injured
creature. The spray deals 1d6 points of fire damage to any creature in that square, and 1 point of
splash damage to all creatures within 5 feet of the spray's target, including the target of this
spell. A creature can only create one spray of burning blood per round. Creatures that do not have
blood (including oozes and most constructs and undead) do not create blood sprays when attacked.
