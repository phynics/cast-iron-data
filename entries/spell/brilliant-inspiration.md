+++
id = "ref/spell/brilliant-inspiration"
kind = "spell"
title = "Brilliant Inspiration"
aon = "SpellDisplay.aspx?ItemName=Brilliant%20Inspiration"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "brilliant_inspiration", path = "json/spells2.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "207"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["language-dependent"]
levels = [
  { class = "Bard", level = 6 },
  { class = "Psychic", level = 8 },
  { class = "Skald", level = 6 },
]
casting_time = "1 standard action"
components = "V"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 round/level and special (see below)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Take best of two d20 rolls.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 6: Bard, Skald\
8: Psychic
Casting time: 1 standard action
Components: V
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level and special (see below)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: one living creature
Descriptors: language-dependent
:::

You open a link between your mind and the subject's mind, giving advice and encouragement for as
long as the spell is in effect. Each time the subject of the spell makes an attack roll, ability
check, or skill check, it rolls two d20s and takes the better result. If any roll is a natural 20,
the spell's effect ends-your brilliant advice is spent.
