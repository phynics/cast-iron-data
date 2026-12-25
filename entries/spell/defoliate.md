+++
id = "ref/spell/defoliate"
kind = "spell"
title = "Defoliate"
aon = "SpellDisplay.aspx?ItemName=Defoliate"
source_ids = ["sargava-the-lost-colony"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "defoliate", path = "json/spells3.json" },
]
access = [
  { name = "Sargava", strength = "common" },
]
[[sources]]
publication = "sargava-the-lost-colony"
page = "28"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a locust)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target or Area", value = "see text" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Clear plants, or deal 2d8 to one plant creature. Clearing affects a line or a spread.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Hunter, Ranger\
2: Arcanist, Druid, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a locust)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Target or Area: see text
:::

You hurl a tiny ball of negative energy, destroying plant life either in a line 60 feet long or a
10-foot-radius spread. This effect removes the cover and concealment provided by trees and
undergrowth, eliminates the movement penalties associated with undergrowth, and so forth.

You may also target a single plant creature with this spell. You must succeed on a ranged touch
attack to hit your target. An affected plant creature takes 2d8 points of damage.
