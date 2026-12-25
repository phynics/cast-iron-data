+++
id = "ref/spell/virtue"
kind = "spell"
title = "Virtue"
aon = "SpellDisplay.aspx?ItemName=Virtue"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "virtue", path = "json/spells11.json" },
]
[[sources]]
publication = "core-rulebook"
page = "365"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Cleric", level = 0 },
  { class = "Druid", level = 0 },
  { class = "Hunter", level = 0 },
  { class = "Inquisitor", level = 0 },
  { class = "Medium", level = 0 },
  { class = "Oracle", level = 0 },
  { class = "Paladin", level = 1 },
  { class = "Psychic", level = 0 },
  { class = "Shaman", level = 0 },
  { class = "Spiritualist", level = 0 },
  { class = "Warpriest", level = 0 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute"
saving_throw = "none"
spell_resistance = "yes (harmless)"
summary = { text = "Subject gains 1 temporary hp.", publication = "core-rulebook", page = "226" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 0: Cleric, Druid, Hunter, Inquisitor, Medium, Oracle, Psychic, Shaman, Spiritualist, Warpriest\
1: Paladin
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 minute
Saving throw: none
Spell resistance: yes (harmless)
Target: creature touched
:::

With a touch, you infuse a creature with a tiny surge of life, granting the subject 1 temporary hit
point.
