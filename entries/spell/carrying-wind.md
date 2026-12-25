+++
id = "ref/spell/carrying-wind"
kind = "spell"
title = "Carrying Wind"
aon = "SpellDisplay.aspx?ItemName=Carrying%20Wind"
source_ids = ["elemental-masters-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "carrying_wind", path = "json/spells2.json" },
]
[[sources]]
publication = "elemental-masters-handbook"
page = "17"

[fields]
kind = "spell"
school = "conjuration"
descriptors = ["air"]
levels = [
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Shaman", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "A wind spirit gives you +10 speed and flight. The bonuses grow with caster level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Druid, Hunter, Shaman
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Target: you
Descriptors: air
:::

When you cast this spell, a wind spirit envelopes you and carries you with it at your direction. You
gain a +10-foot enhancement bonus to your base speed and fly speed while this spell is in effect. If
you don't have a fly speed, you instead gain a fly speed of 10 feet with poor maneuverability. If
your caster level is 10th-14th, the enhancement bonus to these speeds is +20 feet (if applicable,
your temporary fly speed is 20 feet with average maneuverability). If your caster level is 15th or
higher, the enhancement bonus to these speeds is +30 feet (if applicable, your temporary fly speed
is 30 feet with average maneuverability).
