+++
id = "ref/spell/twisted-innards"
kind = "spell"
title = "Twisted Innards"
aon = "SpellDisplay.aspx?ItemName=Twisted%20Innards"
source_ids = ["pathfinder-society-field-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "twisted_innards", path = "json/spells10.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-field-guide"
page = "59"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Magus", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a cocoon tied with string)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "25%+ chance to ignore crits and sneak attack damage. 50% at CL 7th and 75% at CL 13th.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Investigator\
3: Magus, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a cocoon tied with string)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

For the duration of this spell, your vital organs writhe, shift, and move about, making it difficult
to strike you in a vulnerable area. While this spell is in effect, critical hits and sneak attacks
against you have a 25% chance of failing to inflict any additional damage - though you still take
the normal damage from the attack. At 7th level, the chance to ignore additional damage increases to
50%, while at 13th level the chance increases to 75%.
