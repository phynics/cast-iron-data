+++
id = "ref/spell/blade-lash"
kind = "spell"
title = "Blade Lash"
aon = "SpellDisplay.aspx?ItemName=Blade%20Lash"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blade_lash", path = "json/spells12.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "175"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bloodrager", level = 1 },
  { class = "Magus", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "your melee weapon" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Use your weapon like a whip to trip an opponent.", publication = "advanced-class-guide", page = "164" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bloodrager, Magus
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: your melee weapon
:::

Your weapon elongates and becomes whip-like. As part of casting this spell, you can use this weapon
to attempt a trip combat maneuver against one creature within 20 feet, and you gain a +10 bonus on
your roll, after which the weapon returns to its previous form.
