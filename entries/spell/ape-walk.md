+++
id = "ref/spell/ape-walk"
kind = "spell"
title = "Ape Walk"
aon = "SpellDisplay.aspx?ItemName=Ape%20Walk"
source_ids = ["sargava-the-lost-colony"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ape_walk", path = "json/spells.json" },
]
access = [
  { name = "Sargava", strength = "common" },
]
[[sources]]
publication = "sargava-the-lost-colony"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (an ape or monkey paw)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Grant 30-ft. climb speed and +8 racial on Climb. Running 10-ft. jumps need no check.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Hunter, Ranger\
3: Arcanist, Druid, Red Mantis Assassin, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (an ape or monkey paw)
Range: touch
Duration: 10 minutes/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

The subject can climb as well as an ape or monkey, gaining a climb speed of 30 feet and a +8 racial
bonus on Climb skill checks. The affected creature must have her hands free to climb in this manner.
In addition, as long as she has 10 feet of space in which to make a running start, the subject can
make a long jump of up to 10 feet without making an Acrobatics check (an Acrobatics check is still
required to jump longer distances).
