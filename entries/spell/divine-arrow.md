+++
id = "ref/spell/divine-arrow"
kind = "spell"
title = "Divine Arrow"
aon = "SpellDisplay.aspx?ItemName=Divine%20Arrow"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "divine_arrow", path = "json/spells13.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "228"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["good"]
levels = [
  { class = "Paladin", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "one projectile" },
]
duration = "1 round/level or until discharged"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Imbues a projectile with holy energy.", publication = "ultimate-combat", page = "216" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Paladin
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 round/level or until discharged
Saving throw: none
Spell resistance: no
Target: one projectile
Descriptors: good
:::

You imbue a projectile, such as an arrow or shuriken, with holy energy so that it deals extra damage
to undead equal to that dealt by your lay on hands feature. This extra damage is not multiplied on a
critical hit. Although this spell does not expend a daily use of your lay on hands class feature,
you must have at least one daily use available to cast this spell. If the projectile hits a target
or is destroyed before the duration ends, the spell is discharged.
