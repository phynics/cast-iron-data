+++
id = "ref/spell/scarify"
kind = "spell"
title = "Scarify"
aon = "SpellDisplay.aspx?ItemName=Scarify"
source_ids = ["inner-sea-temples"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "scarify", path = "json/spells8.json" },
]
access = [
  { who = "ref/faith/zon-kuthon", strength = "common" },
]
[[sources]]
publication = "inner-sea-temples"
page = "13"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Adept", level = 1 },
  { class = "Alchemist", level = 1 },
  { class = "Antipaladin", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Investigator", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Spiritualist", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Turns 2d6 + level (max +5) damage into nonlethal. Also stops bleeding.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Adept, Alchemist, Antipaladin, Cleric, Druid, Hunter, Inquisitor, Investigator, Oracle, Shaman, Spiritualist, Warpriest, Witch
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

Your touch causes a single creature's skin to produce fibrous tissue that sutures the creature's
wounds, rapidly closing them and leaving jagged scars where the wounds were. The process is painful,
and converts 2d6 points of damage + 1 point per caster level (maximum +5) into nonlethal damage. If
the target creature is immune to nonlethal damage, the spell fails. Damage resistance against
nonlethal damage reduces the amount of damage converted. This effect counts as healing for the
purpose of stopping bleed damage. Kuthites are especially fond of this spell, as it gives them
permanent physical reminders of the all too brief pain they endured.
