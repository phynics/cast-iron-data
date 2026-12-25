+++
id = "ref/spell/embrace-destiny"
kind = "spell"
title = "Embrace Destiny"
aon = "SpellDisplay.aspx?ItemName=Embrace%20Destiny"
source_ids = ["lost-kingdoms"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "embrace_destiny", path = "json/spells4.json" },
]
[[sources]]
publication = "lost-kingdoms"
page = "12"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Oracle", level = 1 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (see text)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Roll a d20 now and use the result for a later roll. Can't replace a roll already made.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Oracle\
2: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level (see text)
Saving throw: none
Spell resistance: no
Target: you
:::

Upon completing this spell, roll a single d20 and record the result. At any point during the
duration of this spell, you may use that roll for a single ability check, attack roll, initiative
check, saving throw, or skill check, using the recorded result in place of a roll. This spell cannot
be used to replace a roll that has already been made; the recorded result must be used instead of a
roll. Once you have used this recorded result or the duration of the spell ends, the spell's effect
ends. You can't have more than one instance of embrace destiny active on you at the same time.
