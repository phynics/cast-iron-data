+++
id = "ref/spell/medusas-bane"
kind = "spell"
title = "Medusa's Bane"
aon = "SpellDisplay.aspx?ItemName=Medusa%27s%20Bane"
source_ids = ["divine-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "medusas_bane", path = "json/spells14.json" },
]
[[sources]]
publication = "divine-anthology"
page = "5"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a tiny fragment of a mirror)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Immune to gazes; reflect one back at its user. Reflecting a gaze ends the spell.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 4: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a tiny fragment of a mirror)
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell causes your eyes to take on a silvery mirror-like quality, transforming your eyes into
metallic-looking orbs that reflect the world you see. Your vision is in no way impaired while this
spell is in effect, but you are granted immunity to gaze attacks for the spell's duration. As an
immediate action, you can reflect a creature's gaze back on itself, forcing the target of the gaze
attack to save against its own gaze weapon or be affected by it. This reflection bypasses the
typical immunity creatures with gaze attacks have to their own race's gaze attack, but does not
bypass any other resistances or immunities the creature might have. Once you choose to reflect a
gaze attack in this manner, the effect of medusa's bane immediately ends.
