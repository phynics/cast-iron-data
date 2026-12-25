+++
id = "ref/spell/mad-monkeys"
kind = "spell"
title = "Mad Monkeys"
aon = "SpellDisplay.aspx?ItemName=Mad%20Monkeys"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mad_monkeys", path = "json/spells6.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "227"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 round"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "swarm of monkeys" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Summon a swarm of mischievous monkeys.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Arcanist, Bard, Druid, Hunter, Skald, Sorcerer, Summoner, Unchained Summoner, Wizard
Casting time: 1 round
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Effect: swarm of monkeys
Subschool: summoning
:::

You summon a swarm of screeching, mischievous monkeys. The swarm understands and obeys your commands
and has the statistics of a monkey swarm. Creatures failing a saving throw against the mad monkeys'
distraction attack are deafened for 1 minute as well as nauseated. The monkeys attempt one disarm or
steal combat maneuver each turn as a free action against any creature that begins its turn in the
swarm, using your caster level plus your casting ability score bonus (Intelligence for wizards;
Wisdom for druids and oracles; Charisma for bards, sorcerers, and summoners) for its CMB. Recovering
an item from the monkeys requires a successful disarm or steal attempt against that CMB + 10. An
object stolen by the monkeys takes swarm damage each round the swarm is in possession of the object.
