+++
id = "ref/spell/strong-jaw"
kind = "spell"
title = "Strong Jaw"
aon = "SpellDisplay.aspx?ItemName=Strong%20Jaw"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "strong_jaw", path = "json/spells15.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "247"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 3 },
  { class = "Ranger", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Natural attacks damage as two sizes bigger.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Hunter, Ranger\
4: Druid
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 minute/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

Laying a hand upon an allied creature's jaw, claws, tentacles, or other natural weapons, you enhance
the power of that creature's natural attacks. Each natural attack that creature makes deals damage
as if the creature were [two sizes larger](ref/misc/damage-die-adjustments) than it actually is. If
the creature is already Gargantuan or Colossal-sized, double the amount of damage dealt by each of
its natural attacks instead. This spell does not actually change the creature's size; all of its
statistics except the amount of damage dealt by its natural attacks remain unchanged.
