+++
id = "ref/spell/aboleths-lung"
kind = "spell"
title = "Aboleth's Lung"
aon = "SpellDisplay.aspx?ItemName=Aboleth%27s%20Lung"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aboleths_lung", path = "json/spells.json" },
]
access = [
  { who = "ref/race/gillman", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "189"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (piece of seaweed)"
range = "touch"
effects = [
  { label = "Target", value = "living creatures touched" },
]
duration = "1 hour/level; see text"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Touched creatures breathe water but no longer air. Those touched split the duration.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Arcanist, Cleric, Druid, Hunter, Oracle, Red Mantis Assassin, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (piece of seaweed)
Range: touch
Duration: 1 hour/level; see text
Saving throw: Will negates
Spell resistance: yes
Target: living creatures touched
:::

> _The following spell is available to the indicated race or ethnicity: [Gillman](ref/race/gillman)_

The targets are able to breathe water, freely. However, they can no longer breathe air. Divide the
duration evenly among all the creatures you touch. This spell has no effect on creatures that can
already breathe water.
