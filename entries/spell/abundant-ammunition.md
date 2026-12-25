+++
id = "ref/spell/abundant-ammunition"
kind = "spell"
title = "Abundant Ammunition"
aon = "SpellDisplay.aspx?ItemName=Abundant%20Ammunition"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "abundant_ammunition", path = "json/spells.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "222"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a single piece of ammunition)"
range = "touch"
effects = [
  { label = "Target", value = "one container touched" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Replaces nonmagical ammunition every round.", publication = "ultimate-combat", page = "211" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Arcanist, Bard, Cleric, Hunter, Oracle, Psychic, Ranger, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a single piece of ammunition)
Range: touch
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: one container touched
Subschool: summoning
:::

When cast on a container such as a quiver or a pouch that contains nonmagical ammunition or shuriken
(including masterwork ammunition or shuriken, but not special materials, alchemical attributes, or
nonmagical treatments on the ammunition), at the start of each round this spell replaces any
ammunition taken from the container the round before. The ammunition taken from the container the
round before vanishes. If, after casting this spell, you cast a spell that enhances projectiles,
such as align weapon or greater magic weapon, on the same container, all projectiles this spell
conjures are affected by that spell.
