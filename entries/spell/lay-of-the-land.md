+++
id = "ref/spell/lay-of-the-land"
kind = "spell"
title = "Lay of the Land"
aon = "SpellDisplay.aspx?ItemName=Lay%20of%20the%20Land"
source_ids = ["faiths-and-philosophies"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lay_of_the_land", path = "json/spells6.json" },
]
[[sources]]
publication = "faiths-and-philosophies"
page = "29"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
]
casting_time = "1 minute"
components = "V, S, M (a piece of soil from the land to be memorized)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 day"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Learn the nearby land; up to +5 to not get lost. Radius: 1 mile per 2 caster levels.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Bard, Cleric, Druid, Hunter, Oracle, Ranger, Skald, Warpriest, Witch
Casting time: 1 minute
Components: V, S, M (a piece of soil from the land to be memorized)
Range: personal
Duration: 1 day
Saving throw: none
Spell resistance: yes
Target: you
:::

In a flash of recognition, you learn about the geography of your surroundings within a radius of 1
mile per 2 caster levels (minimum 1 mile). This instant familiarity grants you an insight bonus
equal to your caster level (maximum +5) on Knowledge (geography) checks and Survival checks to avoid
getting lost so long as you remain in the affected area.

Additionally, for the duration of the spell you can make Knowledge (geography) checks regarding the
affected area as though you were trained in that skill.
