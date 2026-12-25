+++
id = "ref/spell/share-skin-greater"
kind = "spell"
title = "Greater Share Skin"
aon = "SpellDisplay.aspx?ItemName=Share%20Skin%2C%20Greater"
source_ids = ["blood-of-the-moon"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "share_skin_greater", path = "json/spells9.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/share-skin" },
]
access = [
  { name = "Werebears", strength = "common" },
  { name = "Coldborn", strength = "common" },
]
[[sources]]
publication = "blood-of-the-moon"
page = "11"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Witch", level = 8 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "one creature touched" },
]
duration = "1 minute/level or until you return to your body"
saving_throw = "Will negates; see text"
spell_resistance = "yes"
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 8: Witch
Casting time: 1 standard action
Components: V, S
Range: touch
Target: one creature touched
Duration: 1 minute/level or until you return to your body
Saving throw: Will negates; see text
Spell resistance: yes
:::

### Greater Share Skin

This spell functions like [share skin](ref/spell/share-skin), except as noted here.
