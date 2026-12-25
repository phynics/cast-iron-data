+++
id = "ref/spell/betraying-sting"
kind = "spell"
title = "Betraying Sting"
aon = "SpellDisplay.aspx?ItemName=Betraying%20Sting"
source_ids = ["inner-sea-temples"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "betraying_sting", path = "json/spells12.json" },
]
access = [
  { who = "ref/faith/calistria", strength = "typical" },
]
[[sources]]
publication = "inner-sea-temples"
page = "62"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Cleric", level = 6 },
  { class = "Occultist", level = 6 },
  { class = "Oracle", level = 6 },
  { class = "Psychic", level = 6 },
  { class = "Shaman", level = 6 },
  { class = "Warpriest", level = 6 },
  { class = "Witch", level = 6 },
]
casting_time = "1 standard action"
components = "V"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "Will partial"
spell_resistance = "yes"
summary = { text = "Damages only a creature not unfriendly to you. 1d8 per 2 levels; Will partial.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 6: Cleric, Occultist, Oracle, Psychic, Shaman, Warpriest, Witch
Casting time: 1 standard action
Components: V
Range: long (400 ft. + 40 ft./level)
Duration: instantaneous
Saving throw: Will partial
Spell resistance: yes
Target: one creature
:::

You unleash divine power to smite those who wrongly trusted you. The power takes the form of a
yellow-and-black bolt of energy that makes the sound of a thousand angry, swarming wasps. This spell
affects only creatures that have an attitude toward you of indifferent, friendly, or helpful. The
spell deals 1d8 points of damage per 2 caster levels you have.
