+++
id = "ref/spell/creeping-doom"
kind = "spell"
title = "Creeping Doom"
aon = "SpellDisplay.aspx?ItemName=Creeping%20Doom"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "creeping_doom", path = "json/spells3.json" },
]
[[sources]]
publication = "core-rulebook"
page = "262"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Druid", level = 7 },
  { class = "Shaman", level = 7 },
  { class = "Summoner", level = 5 },
  { class = "Unchained Summoner", level = 6 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)/100 ft.; see text"
effects = [
  { label = "Effect", value = "four swarms of insects" },
]
duration = "1 round/level"
saving_throw = "Fortitude partial, see text"
spell_resistance = "no"
summary = { text = "Swarms of centipedes attack at your command.", publication = "core-rulebook", page = "230" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 5: Summoner\
6: Unchained Summoner\
7: Druid, Shaman
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)/100 ft.; see text
Duration: 1 round/level
Saving throw: Fortitude partial, see text
Spell resistance: no
Effect: four swarms of insects
Subschool: summoning
:::

This spell summons four massive swarms of biting and stinging insects. These swarms appear adjacent
to one another, but can be directed to move independently. Treat these swarms as
[centipede swarms](ref/monster/centipede-centipede-swarm) with the following adjustments. The swarms
have 60 hit points each and deal 4d6 points of damage with their swarm attack. The save to resist
their poison and distraction effects is equal to the save DC of this spell. Creatures caught in
multiple swarms only take damage and make saves once.

You may summon the swarms so that they share the area of other creatures. As a standard action, you
can command any number of the swarms to move toward any target within 100 feet of you. You cannot
command any swarm to move more than 100 feet away from you, and if you move more than 100 feet from
any swarm, that swarm remains stationary, attacking any creatures in its area (but can be commanded
again if you move within 100 feet).
