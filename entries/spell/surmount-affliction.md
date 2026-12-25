+++
id = "ref/spell/surmount-affliction"
kind = "spell"
title = "Surmount Affliction"
aon = "SpellDisplay.aspx?ItemName=Surmount%20Affliction"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "surmount_affliction", path = "json/spells10.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "241"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Temporarily suppress one condition.", publication = "ultimate-magic", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 2: Cleric, Inquisitor, Oracle, Spiritualist, Warpriest
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

You temporarily overcome one harmful condition. This does not end the effect causing the condition;
it just suspends that condition's effect for the duration of the spell. You can surmount any one of
the following conditions: blinded, confused, dazed, dazzled, deafened, fatigued, frightened,
paralyzed, shaken, or sickened.
