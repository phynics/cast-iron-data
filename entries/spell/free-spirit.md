+++
id = "ref/spell/free-spirit"
kind = "spell"
title = "Free Spirit"
aon = "SpellDisplay.aspx?ItemName=Free%20Spirit"
source_ids = ["inner-sea-temples"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "free_spirit", path = "json/spells13.json" },
]
access = [
  { who = "ref/faith/cayden-cailean", strength = "common" },
]
[[sources]]
publication = "inner-sea-temples"
page = "23"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Medium", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Spiritualist", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Freedom of movement, +4 vs. fear, but you are drunk. Drunk: -2 on attacks and checks.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Bard, Cleric, Druid, Hunter, Medium, Oracle, Shaman, Skald, Spiritualist, Warpriest, Witch
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell allows you to channel the essence of Cayden Cailean's philosophy, giving you the benefits
of a freedom of movement spell and granting you a +4 bonus on saving throws against fear effects.
The spell also makes you drunk. For the duration of the spell, you take a -2 penalty on attack
rolls, ability checks, skill checks, and [concentration](ref/rule/concentration) checks. If you
somehow remove or avoid these penalties, the spell's duration ends.
