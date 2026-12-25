+++
id = "ref/spell/clay-skin"
kind = "spell"
title = "Clay Skin"
aon = "SpellDisplay.aspx?ItemName=Clay%20Skin"
source_ids = ["potions-and-poisons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "clay_skin", path = "json/spells9.json" },
]
[[sources]]
publication = "potions-and-poisons"
page = "17"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Investigator", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (granite and diamond dust worth 250 gp)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 min./level or until discharged"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "DR 5/adamantine until it stops 5/level (max 50). Lasts 10 min./level until used up.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Alchemist, Arcanist, Bloodrager, Inquisitor, Investigator, Magus, Sorcerer, Summoner, Unchained Summoner, Wizard
Casting time: 1 standard action
Components: V, S, M (granite and diamond dust worth 250 gp)
Range: touch
Duration: 10 min./level or until discharged
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

### Clay Skin

The target's skin becomes as thick and tough as clay, granting the target DR 5/adamantine. Once the
spell has prevented a total of 5 points of damage per caster level (maximum 50 points), it is
discharged and the spell ends.
