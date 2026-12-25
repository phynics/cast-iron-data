+++
id = "ref/spell/blaze-of-glory"
kind = "spell"
title = "Blaze of Glory"
aon = "SpellDisplay.aspx?ItemName=Blaze%20of%20Glory"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blaze_of_glory", path = "json/spells12.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "205"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
descriptors = ["good", "mind-affecting"]
levels = [
  { class = "Paladin", level = 4 },
]
casting_time = "1 standard action or immediate action; see text"
components = "V"
range = "personal"
effects = [
  { label = "Area", value = "30-ft.-radius burst centered on you" },
]
duration = "instantaneous and 1 round/level; see text"
saving_throw = "Will partial"
spell_resistance = "yes"
summary = { text = "Last stand cures good creatures, hurts evil.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Paladin
Casting time: 1 standard action or immediate action; see text
Components: V
Range: personal
Duration: instantaneous and 1 round/level; see text
Saving throw: Will partial
Spell resistance: yes
Area: 30-ft.-radius burst centered on you
Subschool: healing
Descriptors: good, mind-affecting
:::

You fall unconscious but also unleash a spectacular wave of holy energy that heartens and heals your
allies while leaving your opponents daunted and damaged. You can cast this spell as either a
standard action on your turn, or as an immediate action when brought to below 0 hit points. If cast
as a standard action, you are immediately reduced to -1 hit points, but stable, after casting the
spell.

When you cast this spell, any good creature within range is healed for 1d6 points of damage per two
caster levels. All evil creatures within range take the same amount as damage instead (a successful
Will save halves this damage). In addition, all allies and enemies within range are affected as if
by the prayer spell for 1 round per caster level.
