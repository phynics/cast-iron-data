+++
id = "ref/spell/lockjaw"
kind = "spell"
title = "Lockjaw"
aon = "SpellDisplay.aspx?ItemName=Lockjaw"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lockjaw", path = "json/spells6.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "232"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (sticky tree gum)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 round/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Creature gains grab ability with natural attack.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Druid, Hunter, Ranger
Casting time: 1 standard action
Components: V, S, M (sticky tree gum)
Range: touch
Duration: 1 round/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

You give a creature the ability to use one of its natural attacks to firmly attach itself to an
opponent. Choose one of the creature's natural attacks (usually a claw or bite attack). The creature
gains the grab ability with that natural attack, including the +4 bonus on combat maneuver checks to
start or maintain a grapple. A creature with multiple natural attacks can strike at its grappled
opponent with its other natural attacks, but cannot attack any other creature.
