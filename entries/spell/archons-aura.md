+++
id = "ref/spell/archons-aura"
kind = "spell"
title = "Archon's Aura"
aon = "SpellDisplay.aspx?ItemName=Archon%27s%20Aura"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "archons_aura", path = "json/spells.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "206"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["good", "lawful"]
levels = [
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "20 ft."
effects = [
  { label = "Area", value = "20-ft. radius centered on you" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Aura penalizes enemy attacks and AC.", publication = "ultimate-magic", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Cleric, Oracle, Paladin, Warpriest
Casting time: 1 standard action
Components: V, S
Range: 20 ft.
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Area: 20-ft. radius centered on you
Descriptors: good, lawful
:::

You gain a powerful aura, similar to an archon's aura of menace. Any hostile creature within a
20-foot radius of you must make a Will save to resist the effects of this aura. If the creature
fails, it takes a -2 penalty on attack rolls and saving throws and to Armor Class for the duration
of this spell, or until it successfully hits you with an attack. A creature that has resisted or
broken the effect cannot be affected again by this particular casting of archon's aura.
