+++
id = "ref/spell/influence-wild-magic"
kind = "spell"
title = "Influence Wild Magic"
aon = "SpellDisplay.aspx?ItemName=Influence%20Wild%20Magic"
source_ids = ["people-of-the-wastes"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "influence_wild_magic", path = "json/spells14.json" },
]
access = [
  { name = "Arclords of Nex", strength = "common" },
  { name = "Blood Lords of Geb", strength = "common" },
]
[[sources]]
publication = "people-of-the-wastes"
page = "29"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Effect", value = "20-foot-radius burst of stabilizing magic centered on you" },
]
duration = "10 minutes/level"
saving_throw = "none (harmless)"
spell_resistance = "no (harmless)"
summary = { text = "Wild magic mishaps: the caster picks 1 of 2. Works within 20 ft. of you.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 2: Arcanist, Bard, Cleric, Druid, Hunter, Medium, Mesmerist, Oracle, Ranger, Skald, Sorcerer, Summoner, Unchained Summoner, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 10 minutes/level
Saving throw: none (harmless)
Spell resistance: no (harmless)
Effect: 20-foot-radius burst of stabilizing magic centered on you
:::

This spell creates an area of stabilizing magical energy that emanates from you. Any creature within
this area that fails a [concentration](ref/rule/concentration) check to cast a spell normally in an
area of wild magic rolls twice to determine the wild magic effect and choose its preferred result.
