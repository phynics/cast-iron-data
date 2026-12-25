+++
id = "ref/spell/summon-flight-of-eagles"
kind = "spell"
title = "Summon Flight of Eagles"
aon = "SpellDisplay.aspx?ItemName=Summon%20Flight%20of%20Eagles"
source_ids = ["adventurers-guide", "andoran-spirit-of-liberty"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "summon_flight_of_eagles", path = "json/spells16.json" },
]
access = [
  { who = "ref/rule/aff-vangard", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "77"
[[sources]]
publication = "andoran-spirit-of-liberty"
page = "27"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Bloodrager", level = 4 },
  { class = "Druid", level = 6 },
  { class = "Hunter", level = 4 },
  { class = "Ranger", level = 4 },
  { class = "Shaman", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Summoner", level = 6 },
  { class = "Unchained Summoner", level = 6 },
  { class = "Witch", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 round"
components = "V, S, F (a gold feather worth 100 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "1d4+1 summoned creatures" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Summon 1d4+1 giant eagles as fighters or mounts. They last 10 minutes per level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Bloodrager, Hunter, Ranger\
6: Arcanist, Druid, Shaman, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard
Casting time: 1 round
Components: V, S, F (a gold feather worth 100 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Effect: 1d4+1 summoned creatures
Subschool: summoning
:::

You summon 1d4+1 giant eagles to serve as you designate. The summoned birds can fight if you wish,
but can also serve as mounts.
