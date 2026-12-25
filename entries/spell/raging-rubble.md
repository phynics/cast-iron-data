+++
id = "ref/spell/raging-rubble"
kind = "spell"
title = "Raging Rubble"
aon = "SpellDisplay.aspx?ItemName=Raging%20Rubble"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "raging_rubble", path = "json/spells8.json" },
]
access = [
  { who = "ref/race/oread", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "149"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["earth"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 round"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "one swarm of stones" },
]
duration = "concentration + 2 rounds"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Animate rubble into a swarm that deals 1d6 damage. Also distracts creatures inside.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Arcanist, Bloodrager, Bard, Cleric, Druid, Hunter, Oracle, Red Mantis Assassin, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 round
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: concentration + 2 rounds
Saving throw: none
Spell resistance: yes
Effect: one swarm of stones
Descriptors: earth
:::

> _[Oreads](ref/race/oread) have access to the following spell._

You animate an area of rubble, gravel, or other small stones, creating a dangerous, rolling area of
debris. The animated rubble has a space of 10 feet and acts like a [swarm](ref/subtype/swarm),
damaging (1d6 hit points) and distracting (DC 12) anything within it. As a move action, you can
direct the rubble to move up to 10 feet. If the rubble is attacked, treat it as a Medium animated
object with the young creature simple template and the swarm subtype.
