+++
id = "ref/spell/sense-vitals"
kind = "spell"
title = "Sense Vitals"
aon = "SpellDisplay.aspx?ItemName=Sense%20Vitals"
source_ids = ["dirty-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sense_vitals", path = "json/spells15.json" },
]
[[sources]]
publication = "dirty-tactics-toolbox"
page = "31"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a drop of blood)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Gain sneak attack +1d6 per 3 levels (max 5d6). Works within 30 ft. of you.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Antipaladin, Arcanist, Bard, Hunter, Ranger, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a drop of blood)
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell makes your eyes shine blood red and allows you to see the vital areas and weak points of
creatures within 30 feet of you as a warm glow. This allows you to use any manufactured weapon to
make sneak attacks, as the rogue ability of the same name, dealing an additional 1d6 points of
damage; this additional damage increases by 1d6 for every 3 caster levels you possess beyond 3rd, to
a maximum of +5d6 at 15th level. This additional damage stacks with other sources of precision
damage.
