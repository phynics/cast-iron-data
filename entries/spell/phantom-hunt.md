+++
id = "ref/spell/phantom-hunt"
kind = "spell"
title = "Phantom Hunt"
aon = "SpellDisplay.aspx?ItemName=Phantom%20Hunt"
source_ids = ["advanced-class-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "phantom_hunt", path = "json/spells7.json" },
]
[[sources]]
publication = "advanced-class-origins"
page = "31"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Ranger", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal (see text)"
effects = [
  { label = "Target", value = "you and one animal companion within 30 ft." },
]
duration = "1 hour/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "You and companion gain darkvision, +40 ft. speed. An attack by or on either ends it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Druid, Hunter, Ranger
Casting time: 1 standard action
Components: V, S, DF
Range: personal (see text)
Duration: 1 hour/level (D)
Saving throw: none
Spell resistance: no
Target: you and one animal companion within 30 ft.
:::

You affect yourself and a single animal companion within 30 feet of you. Both you and the animal
companion gain [darkvision](ref/rule/darkvision) to 100 feet, [tremorsense](ref/umr/tremorsense) to
20 feet, and a 40-foot enhancement bonus to movement. Furthermore, you can track while moving at
full speed without taking any penalty. If you already have the ability to track at full speed, you
gain a +4 bonus on Survival checks while tracking instead.

The duration of this spell immediately ends if you or the animal companion attack another creature
or are attacked by another creature.
