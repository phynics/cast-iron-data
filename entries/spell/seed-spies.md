+++
id = "ref/spell/seed-spies"
kind = "spell"
title = "Seed Spies"
aon = "SpellDisplay.aspx?ItemName=Seed%20Spies"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "seed_spies", path = "json/spells15.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/insect-spies" },
]
access = [
  { who = "ref/race/gathlain", strength = "typical" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "14"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 round"
components = "V, S, M (a drop of honey)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "up to one insect spy/4 levels" },
]
duration = "10 minutes/level (D)"
saving_throw = "none"
spell_resistance = "no"
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Druid, Hunter, Occultist, Ranger\
3: Arcanist, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 round
Components: V, S, M (a drop of honey)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level (D)
Saving throw: none
Spell resistance: no
Effect: up to one insect spy/4 levels
:::

> _[Gathlains](ref/race/gathlain) have access to the following spell._

This spell functions as [insect spies](ref/spell/insect-spies), except it creates wafting seeds with
magical intellect instead of insects. The seeds can hear but not see. They fly at a speed of 10 feet
(good maneuverability), but they can't crawl or climb, although they can cling to rough, soft, or
sticky creatures or surfaces.
