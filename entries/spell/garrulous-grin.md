+++
id = "ref/spell/garrulous-grin"
kind = "spell"
title = "Garrulous Grin"
aon = "SpellDisplay.aspx?ItemName=Garrulous%20Grin"
source_ids = ["spymasters-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "garrulous_grin", path = "json/spells13.json" },
]
[[sources]]
publication = "spymasters-handbook"
page = "28"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["fear", "mind-affecting"]
levels = [
  { class = "Antipaladin", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Witch", level = 3 },
]
casting_time = "1 round"
components = "S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 hour/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target seems guilty: -4 to persuade or sway others.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 2: Antipaladin, Bard, Inquisitor, Mesmerist, Psychic, Shaman, Skald, Spiritualist\
3: Witch
Casting time: 1 round
Components: S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: one creature
Descriptors: fear, mind-affecting
:::

This Nidalese spell plants a seed of supernatural fear deep in a subject's mind, causing self-doubt,
stuttering, and evasiveness. Affected creatures have difficulty meeting anyone's gaze and seem
dishonest or guilty. The target takes a -4 penalty on Bluff and Diplomacy checks to convince another
of the truth of her words, and on Diplomacy or Intimidate checks to influence another creature's
attitude.
