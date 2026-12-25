+++
id = "ref/spell/shadow-body"
kind = "spell"
title = "Shadow Body"
aon = "SpellDisplay.aspx?ItemName=Shadow%20Body"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shadow_body", path = "json/spells15.json" },
]
[[sources]]
publication = "occult-adventures"
page = "186"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Spiritualist", level = 5 },
  { class = "Witch", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Turn your body into a living shadow.", publication = "occult-adventures", page = "154" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Spiritualist\
7: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: polymorph
:::

You exchange the crude matter of your material body with the insubstantial essence of the Plane of
Shadow, becoming a living shadow yourself. You are visible as an unattached shadow in bright light
or normal light, but you gain total [concealment](ref/rule/concealment) in dim light or darkness.
Against creatures with [darkvision](ref/rule/darkvision), you gain concealment rather than total
concealment. Your shadow body is incorporeal for most purposes, though you can't fly or pass through
solid objects or creatures. However, you can move at your normal speed along any surface, including
horizontal and vertical surfaces and liquids, and you are never slowed by difficult terrain. Your
size doesn't change.

You can speak and cast spells and perform mental actions, but you have no physical substance and
cannot manipulate objects or attack physically. You can deliver touch spells and effects as if
making an incorporeal touch attack. Your equipment merges with your shadow body, so you can't cast
spells with a material component unless those spells are prepared with
[Eschew Materials](ref/feat/eschew-materials).
