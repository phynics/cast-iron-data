+++
id = "ref/spell/vomit-swarm"
kind = "spell"
title = "Vomit Swarm"
aon = "SpellDisplay.aspx?ItemName=Vomit%20Swarm"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vomit_swarm", path = "json/spells11.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "254"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 standard action"
components = "S"
range = "personal"
effects = [
  { label = "Effect", value = "one swarm of spiders" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Produces a spider swarm that fights for you.", publication = "advanced-players-guide", page = "190" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Alchemist, Investigator, Witch
Casting time: 1 standard action
Components: S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Effect: one swarm of spiders
Subschool: summoning
:::

You vomit forth a [swarm of spiders](ref/monster/spider-spider-swarm) that attacks all other
creatures within its area. The swarm begins adjacent to you, but if no living creatures are within
its area, it moves in one direction of your choosing at its normal speed. You can move the swarm or
change the swarm's direction by spending a standard action to concentrate on the swarm, otherwise it
continues moving in its current direction. If your caster level is at least 7th, you can vomit forth
a [swarm of wasps](ref/monster/wasp-wasp-swarm) instead. Finally, if your caster level is at least
13th, you can vomit forth a [swarm of army ants](ref/monster/ant-army-ant-swarm).
