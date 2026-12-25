+++
id = "ref/spell/acute-senses"
kind = "spell"
title = "Acute Senses"
aon = "SpellDisplay.aspx?ItemName=Acute%20Senses"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "acute_senses", path = "json/spells.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "205"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Skald", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a glass lens)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 minute/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes"
summary = { text = "Subject gains a bonus on Perception checks.", publication = "ultimate-magic", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Bard, Hunter, Inquisitor, Investigator, Psychic, Ranger, Skald
Casting time: 1 standard action
Components: V, S, M (a glass lens)
Range: touch
Duration: 1 minute/level
Saving throw: Will negates (harmless)
Spell resistance: yes
Target: creature touched
:::

The target gains a +10 enhancement bonus on Perception checks. The bonus increases to +20 at caster
level 8th, and +30 (the maximum) at caster level 16th.
