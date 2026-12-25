+++
id = "ref/spell/blur"
kind = "spell"
title = "Blur"
aon = "SpellDisplay.aspx?ItemName=Blur"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blur", path = "json/spells2.json" },
]
[[sources]]
publication = "core-rulebook"
page = "251"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Attacks miss subject 20% of the time.", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Alchemist, Arcanist, Bard, Investigator, Magus, Medium, Mesmerist, Occultist, Psychic, Red Mantis Assassin, Skald, Sorcerer, Spiritualist, Summoner, Unchained Summoner, Wizard
Casting time: 1 standard action
Components: V
Range: touch
Duration: 1 minute/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Subschool: glamer
:::

The subject's outline appears blurred, shifting, and wavering. This distortion grants the subject
concealment (20% miss chance).

A see invisibility spell does not counteract the blur effect, but a true seeing spell does.

Opponents that cannot see the subject ignore the spell's effect (though fighting an unseen opponent
carries penalties of its own).
