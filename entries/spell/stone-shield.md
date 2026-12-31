+++
id = "ref/spell/stone-shield"
kind = "spell"
title = "Stone Shield"
aon = "SpellDisplay.aspx?ItemName=Stone%20Shield"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stone_shield", path = "json/spells9.json" },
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
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Magus", level = 2 },
  { class = "Oracle", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Summoner", level = 1 },
  { class = "Unchained Summoner", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 immediate action"
components = "V, S, DF"
range = "0 ft."
effects = [
  { label = "Effect", value = "stone wall whose area is one 5-ft. square" },
]
duration = "1 round"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Stone slab gives cover: +4 AC, +2 Reflex, 1 round. Needs adjacent earth or stone.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Arcanist, Bloodrager, Cleric, Druid, Hunter, Oracle, Shaman, Sorcerer, Summoner, Unchained Summoner, Warpriest, Wizard\
2: Magus
Casting time: 1 immediate action
Components: V, S, DF
Range: 0 ft.
Duration: 1 round
Saving throw: none
Spell resistance: no
Effect: stone wall whose area is one 5-ft. square
Subschool: creation
Descriptors: earth
:::

> _[Oreads](ref/race/oread) have access to the following spell._

A 1-inch-thick slab of stone springs up from the ground, interposing itself between you and an
opponent of your choice. The stone shield provides you with cover from that enemy until the
beginning of your next turn, granting you a +4 bonus to Armor Class and a +2 bonus on Reflex saving
throws. If the opponent's attack misses you by 4 or less, the attack strikes the shield instead. The
stone shield has [hardness](ref/rule/breaking-things#sec-smashing-an-object) 8 and 15 hit points. If
the shield is destroyed, the spell ends and the shield crumbles away into nothingness. Spells and
effects that damage an area deal damage to the shield.

You cannot use this spell if you are not adjacent to a large area of earth or stone such as the
ground or a wall. At 4th level, a [qinggong monk](ref/arc-monk/qinggong-monk) may select this spell
as a ki power costing 1 ki point to activate.
