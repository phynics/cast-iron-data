+++
id = "ref/spell/cleromancy"
kind = "spell"
title = "Cleromancy"
aon = "SpellDisplay.aspx?ItemName=Cleromancy"
source_ids = ["occult-mysteries"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cleromancy", path = "json/spells2.json" },
]
[[sources]]
publication = "occult-mysteries"
page = "50"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Oracle", level = 2 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 full-round action"
components = "V, S, F/DF (a set of 64 chicken bones)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/caster level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Roll 1d4/level to get luck bonuses for d20 rolls. Uses equal the dice in one set.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Cleric, Oracle, Warpriest\
3: Arcanist, Druid, Hunter, Inquisitor, Sorcerer, Wizard
Casting time: 1 full-round action
Components: V, S, F/DF (a set of 64 chicken bones)
Range: personal
Duration: 1 round/caster level
Saving throw: none
Spell resistance: no
Target: you
:::

Cleromancy involves casting bones and interpreting the results. Those able to arrive at the proper
interpretation are granted knowledge of coming events. Roll 1d4 per caster level. Group the dice by
like results, and choose one of the groups. For the duration of cleromancy, you can apply a luck
bonus equal to the result of the selected dice to any d20 roll. You can apply this bonus to a number
of rolls equal to the number of dice in the group. If cleromancy expires before you are able to
allocate the total number of allotted bonuses, the remaining bonuses are lost.
