+++
id = "ref/spell/forced-quiet"
kind = "spell"
title = "Forced Quiet"
aon = "SpellDisplay.aspx?ItemName=Forced%20Quiet"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "forced_quiet", path = "json/spells13.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "221"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["sonic"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "S"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target cannot make loud noises.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Arcanist, Bard, Inquisitor, Mesmerist, Psychic, Red Mantis Assassin, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: S
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Descriptors: sonic
:::

With a gesture, you muffle sound around the target, making it unable to yell or otherwise make loud
noises. This does not affect spellcasting by the target. The target can still use sonic effects, but
the DC of these effects decreases by 2. The target gains a +2 bonus on saving throws against sonic
effects. The target gains a +4 circumstance bonus on Stealth checks.
