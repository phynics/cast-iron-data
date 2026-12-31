+++
id = "ref/spell/insect-plague"
kind = "spell"
title = "Insect Plague"
aon = "SpellDisplay.aspx?ItemName=Insect%20Plague"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "insect_plague", path = "json/spells14.json" },
]
[[sources]]
publication = "core-rulebook"
page = "301"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Cleric", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Shaman", level = 5 },
  { class = "Summoner", level = 4 },
  { class = "Unchained Summoner", level = 5 },
  { class = "Warpriest", level = 5 },
]
casting_time = "1 round"
components = "V, S, DF"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Effect", value = "one swarm of wasps per three levels, each of which must be adjacent to at least one other swarm" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Wasp swarms attack creatures.", publication = "core-rulebook", page = "228" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Summoner\
5: Cleric, Druid, Hunter, Oracle, Shaman, Unchained Summoner, Warpriest
Casting time: 1 round
Components: V, S, DF
Range: long (400 ft. + 40 ft./level)
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Effect: one swarm of wasps per three levels, each of which must be adjacent to at least one other swarm
Subschool: summoning
:::

You summon a number of [swarms of wasps](ref/monster/wasp-wasp-swarm) (one per three levels, to a maximum of six swarms at 18th
level). The swarms must be summoned so that each one is adjacent to at least one other swarm (that
is, the swarms must fill one contiguous area). You may summon the wasp swarms so that they share the
area of other creatures. Each swarm attacks any creatures occupying its area. The swarms are
stationary after being summoned, and won't pursue creatures that flee.
