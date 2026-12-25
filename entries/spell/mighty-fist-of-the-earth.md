+++
id = "ref/spell/mighty-fist-of-the-earth"
kind = "spell"
title = "Mighty Fist of the Earth"
aon = "SpellDisplay.aspx?ItemName=Mighty%20Fist%20of%20the%20Earth"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mighty_fist_of_the_earth", path = "json/spells14.json" },
]
access = [
  { who = "ref/race/oread", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "149"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["earth"]
levels = [
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Rock strikes a foe for your unarmed strike damage. Counts as ki strike if you have ki.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Cleric, Druid, Hunter, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Target: one creature
Subschool: creation
Descriptors: earth
:::

> _[Oreads](ref/race/oread) have access to the following spell._

You create a fist-sized rock that flies toward one enemy. Make an unarmed strike attack roll against
the target as if it were in your threatened area. If the attack is successful, the rock deals
bludgeoning damage to the target as if you had hit the target with your unarmed strike. If you have
a ki pool, as long as you have at least 1 point in your ki pool, the rock counts as a ki strike.

At 4th level, a [qinggong monk](ref/arc-monk/qinggong-monk) may select this spell as a ki power
costing 1 ki point to activate (if the monk has 0 ki points after activating this ki power, the rock
does not count as a ki strike).
