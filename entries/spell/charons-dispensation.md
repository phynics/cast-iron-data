+++
id = "ref/spell/charons-dispensation"
kind = "spell"
title = "Charon's Dispensation"
aon = "SpellDisplay.aspx?ItemName=Charon%27s%20Dispensation"
source_ids = ["book-of-the-damned", "book-of-the-damned-volume-3-horsemen-of-the-apocalypse"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "charons_dispensation", path = "json/spells2.json" },
]
[[sources]]
publication = "book-of-the-damned"
page = "183"
[[sources]]
publication = "book-of-the-damned-volume-3-horsemen-of-the-apocalypse"
page = "38"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Medium", level = 4 },
  { class = "Mesmerist", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Psychic", level = 4 },
  { class = "Shaman", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Warpriest", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (2 silver coins)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature/level" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Immune to Styx water; +4 vs. memory effects. No help with breathing water.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 4: Arcanist, Cleric, Inquisitor, Medium, Mesmerist, Oracle, Psychic, Shaman, Sorcerer, Spiritualist, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (2 silver coins)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one creature/level
:::

The target of this spell gains immunity to the harmful effects of touching or drinking from the
River Styx and a +4 profane bonus on saves against effects that alter or suppress memory (such as
[modify memory](ref/spell/modify-memory) or [mindwipe](ref/spell/mindwipe)). This does not grant the
target the ability to breathe water, nor does it grant any protection against creatures or mundane
hazards such as rapids. The spell has no power to restore memory to a creature already suffering
from an existing fugue or amnesia state.
