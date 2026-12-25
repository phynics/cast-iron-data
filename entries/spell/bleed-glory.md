+++
id = "ref/spell/bleed-glory"
kind = "spell"
title = "Bleed Glory"
aon = "SpellDisplay.aspx?ItemName=Bleed%20Glory"
source_ids = ["mythic-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bleed_glory", path = "json/spells12.json" },
]
[[sources]]
publication = "mythic-adventures"
page = "113"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["curse"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Medium", level = 1 },
  { class = "Mesmerist", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one mythic creature" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Mythic target pays 1 more mythic power per use.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Medium\
3: Arcanist, Cleric, Mesmerist, Oracle, Psychic, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Target: one mythic creature
Descriptors: curse
:::

The mythic power cost for all path abilities, feats, spells, and other effects used by the target
increases by 1.
