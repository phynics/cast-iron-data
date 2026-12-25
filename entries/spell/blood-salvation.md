+++
id = "ref/spell/blood-salvation"
kind = "spell"
title = "Blood Salvation"
aon = "SpellDisplay.aspx?ItemName=Blood%20Salvation"
source_ids = ["advanced-class-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blood_salvation", path = "json/spells2.json" },
]
[[sources]]
publication = "advanced-class-origins"
page = "30"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Bloodrager", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (d; see below)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "You are immune to your own damaging area spells. Dismiss to ignore another's blast.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Bloodrager
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level (d; see below)
Saving throw: none
Spell resistance: no
Target: you
:::

While under the effect of this spell, you're immune to any damaging area spells you cast. You can
dismiss this spell as an immediate action when you are caught within the area of someone else's
damaging area spell; if you do, you're immune to that particular casting of that spell as well. If
you have the blood casting class feature, you can cast this spell as a swift action instead of a
standard action while you're in a bloodrage.
