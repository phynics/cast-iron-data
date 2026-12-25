+++
id = "ref/spell/hunters-friend"
kind = "spell"
title = "Hunter's Friend"
aon = "SpellDisplay.aspx?ItemName=Hunter%27s%20Friend"
source_ids = ["animal-archive"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hunters_friend", path = "json/spells5.json" },
]
[[sources]]
publication = "animal-archive"
page = "24"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "your animal companion" },
]
duration = "1 hour/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Share nature class abilities with your companion. One ability per 4 caster levels.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Hunter, Ranger\
3: Druid
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 hour/level (D)
Saving throw: Will negates (harmless)
Spell resistance: no
Target: your animal companion
:::

Your animal companion works in perfect harmony with your mastery of nature. You share one of the
following class abilities with your companion for every 4 caster levels you possess: camouflage,
favored enemy, favored terrain, hide in plain sight, resist nature's lure, swift tracker, trackless
step, venom immunity, and woodland stride. You must have the ability in question to share it with
your companion, and it functions for your companion just as it functions for you, save that each
favored enemy or favored terrain you share counts as a separate class ability for the purpose of
this spell.

At the GM's discretion, you may instead share an ability granted by an archetype that substitutes
for one of the above abilities, such as the arctic endurance, arctic native, icewalking, and
snowcaster abilities of an arctic druid.
