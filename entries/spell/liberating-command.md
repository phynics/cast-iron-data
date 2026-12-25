+++
id = "ref/spell/liberating-command"
kind = "spell"
title = "Liberating Command"
aon = "SpellDisplay.aspx?ItemName=Liberating%20Command"
source_ids = ["ultimate-combat", "andoran-spirit-of-liberty"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "liberating_command", path = "json/spells6.json" },
]
access = [
  { name = "Andoran", strength = "common" },
]
[[sources]]
publication = "ultimate-combat"
page = "233"
[[sources]]
publication = "andoran-spirit-of-liberty"
page = "27"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Medium", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 immediate action"
components = "V"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target makes an Escape Artist check as an immediate action and gains a bonus on it.", publication = "ultimate-combat", page = "212" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bard, Cleric, Druid, Hunter, Medium, Occultist, Oracle, Paladin, Psychic, Ranger, Red Mantis Assassin, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 immediate action
Components: V
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one creature
:::

If the target is bound, grappled, or otherwise restrained, he may make an Escape Artist check to
escape as an immediate action. He gains a competence bonus on this check equal to twice your caster
level (maximum +20). This spell has no effect if the target could not get free by using the Escape
Artist skill (for example, if he were under the effects of a hold person spell or paralyzed by
Strength damage).
