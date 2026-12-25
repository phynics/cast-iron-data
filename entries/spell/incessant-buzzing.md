+++
id = "ref/spell/incessant-buzzing"
kind = "spell"
title = "Incessant Buzzing"
aon = "SpellDisplay.aspx?ItemName=Incessant%20Buzzing"
source_ids = ["inner-sea-temples"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "incessant_buzzing", path = "json/spells14.json" },
]
access = [
  { who = "ref/faith/calistria", strength = "typical" },
]
[[sources]]
publication = "inner-sea-temples"
page = "62"

[fields]
kind = "spell"
school = "illusion"
subschools = ["figment"]
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (insect wing)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "10-ft.-diameter sphere" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Illusory wasp swarm hampers skills and spellcasting. You can move the swarm 40 ft.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Antipaladin, Arcanist, Bard, Psychic, Shaman, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (insect wing)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Effect: 10-ft.-diameter sphere
Subschool: figment
:::

You summon an illusory swarm of angry wasps that fills a 10-foot-diameter sphere. You can summon it
so that it shares an area with other creatures, and you can move it up to 40 feet each round as a
move action. Creatures caught inside the swarm's area of effect cannot use skills that require
patience or concentration. Additionally, spellcasters within the area must succeed at a caster level
check (DC = 20 + level of spell to be cast) in order to cast spells. On a failed caster level check,
the spell is lost. While the buzzing is unpleasant, it is not so loud as to drown out other noises
or make communication difficult.
