+++
id = "ref/spell/nereids-grace"
kind = "spell"
title = "Nereid's Grace"
aon = "SpellDisplay.aspx?ItemName=Nereid%27s%20Grace"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "nereids_grace", path = "json/spells7.json" },
]
access = [
  { who = "ref/race/undine", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "179"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Unarmored, add your Cha as deflection to AC and CMD. Max +3, rising to +6 at 18th.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Druid, Hunter, Witch
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Undines](ref/race/undine) have access to the following spell._

You radiate the unearthly grace of a nereid. If you're not wearing armor, you gain a deflection
bonus to your AC and CMD equal to your Charisma bonus (maximum +3). The maximum increases by 1 for
every 6 levels you possess (maximum +6 at 18th level).
