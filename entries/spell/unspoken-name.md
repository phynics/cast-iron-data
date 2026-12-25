+++
id = "ref/spell/unspoken-name"
kind = "spell"
title = "Unspoken Name"
aon = "SpellDisplay.aspx?ItemName=Unspoken%20Name"
source_ids = ["pathfinder-140-eulogy-for-roslars-coffer"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unspoken_name", path = "json/spells11.json" },
]
access = [
  { who = "ref/faith/arazni", strength = "typical" },
]
[[sources]]
publication = "pathfinder-140-eulogy-for-roslars-coffer"
page = "73"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 minute"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "24 hours or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Learn who next calls you by a chosen name. Gives looks and location; 1-mile range.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Arcanist, Cleric, Inquisitor, Oracle, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 minute
Components: V, S
Range: personal
Duration: 24 hours or until discharged
Saving throw: none
Spell resistance: no
Target: you
:::

Prized among those who seek to monitor the attention paid to them, this spell is said to be used by
[Arazni](ref/faith/arazni) to identify those followers who dare refer to her as "the Harlot Queen"
so she might summarily dismiss them. When you cast this spell, designate a word, phrase, or name. If
a creature within 1 mile of you uses that word, phrase, or name to refer to you, you immediately
learn that creature's name, appearance, and location. This discharges the spell.
