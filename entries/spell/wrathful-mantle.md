+++
id = "ref/spell/wrathful-mantle"
kind = "spell"
title = "Wrathful Mantle"
aon = "SpellDisplay.aspx?ItemName=Wrathful%20Mantle"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "wrathful_mantle", path = "json/spells16.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "257"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["force", "light"]
levels = [
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch or 5 ft.; see text"
effects = [
  { label = "Target", value = "creature touched or all creatures within 5 ft.; see text" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Subject gets +1/four levels on all saves.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Cleric, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: touch or 5 ft.; see text
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched or all creatures within 5 ft.; see text
Descriptors: force, light
:::

A shimmering mantle of light shrouds the subject, casting light like a torch. The subject of the
spell gains a +1 resistance bonus on all saving throws per four caster levels (maximum +5 at 20th
level). The subject can end the wrathful mantle at any time as a swift action to deal 2d8 points of
force damage to all creatures within 5 feet.
