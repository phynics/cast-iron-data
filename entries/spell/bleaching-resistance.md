+++
id = "ref/spell/bleaching-resistance"
kind = "spell"
title = "Bleaching Resistance"
aon = "SpellDisplay.aspx?ItemName=Bleaching%20Resistance"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bleaching_resistance", path = "json/spells12.json" },
]
access = [
  { who = "ref/race/gnome", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "218"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Arcanist", level = 6 },
  { class = "Druid", level = 6 },
  { class = "Hunter", level = 6 },
  { class = "Investigator", level = 4 },
  { class = "Sorcerer", level = 6 },
  { class = "Spiritualist", level = 4 },
  { class = "Witch", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "24 hours"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Ignore the Bleaching's drain on your ability mods. Other Bleaching harm still applies.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Alchemist, Investigator, Spiritualist\
6: Arcanist, Druid, Hunter, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 24 hours
Saving throw: none
Spell resistance: no
Target: you
Subschool: compulsion
Descriptors: mind-affecting
:::

> _The following spell is available to the indicated race or ethnicity: [Gnome](ref/race/gnome)_

Ability score drain from the Bleaching doesn't affect your ability score modifiers while you're
affected by this spell. This spell does not remove the Bleaching's effect on your appearance, nor
does it prevent you from suffering further ability penalties, dying, or becoming a bleachling as a
result of the Bleaching.
