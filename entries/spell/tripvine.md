+++
id = "ref/spell/tripvine"
kind = "spell"
title = "Tripvine"
aon = "SpellDisplay.aspx?ItemName=Tripvine"
source_ids = ["faction-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tripvine", path = "json/spells10.json" },
]
access = [
  { who = "ref/faith/green-faith", strength = "common" },
]
[[sources]]
publication = "faction-guide"
page = "62"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "10-foot-long rope or vine" },
]
duration = "10 minutes/level"
saving_throw = "Reflex negates"
spell_resistance = "no"
summary = { text = "An animated rope or vine trips nearby creatures. Aware foes get +4 CMD against it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bard, Druid, Hunter, Red Mantis Assassin, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 10 minutes/level
Saving throw: Reflex negates
Spell resistance: no
Target: 10-foot-long rope or vine
:::

You animate a rope, vine, or similar object so that it attempts to trip any creature that comes
near. The rope attacks anything in a 10-foot-square area you designate. The rope does not provoke an
attack of opportunity. Its CMB is equal to your caster level +2. A tripped target that was running,
jumping, or charging takes 1d6 points of nonlethal damage. Creatures aware of the tripvine gain a +4
bonus to their CMD against it.

The Green Faith created this spell, but it is now common.
