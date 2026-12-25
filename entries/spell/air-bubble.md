+++
id = "ref/spell/air-bubble"
kind = "spell"
title = "Air Bubble"
aon = "SpellDisplay.aspx?ItemName=Air%20Bubble"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "air_bubble", path = "json/spells.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "222"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "S, M/DF (a small bladder filled with air)"
range = "touch"
effects = [
  { label = "Target", value = "one creature or one object no larger than a Large two-handed weapon" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Creates a small pocket of air around your head or an object.", publication = "ultimate-combat", page = "212" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Arcanist, Cleric, Druid, Hunter, Oracle, Psychic, Ranger, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: S, M/DF (a small bladder filled with air)
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one creature or one object no larger than a Large two-handed weapon
Subschool: creation
:::

Air bubble creates a small pocket of breathable air that surrounds the touched creature's head or
the touched object. The air bubble allows the creature touched to breathe underwater or in similar
airless environments, or protects the object touched from water damage.

A firearm within an air bubble can be loaded - assuming the black powder comes from a powder horn, a
cartridge, or some other airtight protective device - and fired. When shooting such a firearm
underwater, the shot still takes the standard -2 penalty on attack rolls for every 5 feet of water
the bullet passes through, in addition to normal penalties due to range. If a firearm within the air
bubble explodes, the explosion occurs normally.
