+++
id = "ref/spell/muffle-sound"
kind = "spell"
title = "Muffle Sound"
aon = "SpellDisplay.aspx?ItemName=Muffle%20Sound"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "muffle_sound", path = "json/spells7.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "188"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 round"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "1 ally/level" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Allies gain a bonus on Stealth checks but risk verbal spell failure.", publication = "advanced-class-guide", page = "163" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Bard, Cleric, Inquisitor, Mesmerist, Oracle, Psychic, Skald, Warpriest
Casting time: 1 round
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level (D)
Saving throw: Will negates
Spell resistance: yes
Targets: 1 ally/level
Subschool: glamer
:::

You suppress sounds made by the targets, granting them a +4 bonus on Stealth checks. The targets
have a 20% chance of spell failure when casting spells with verbal components or using abilities
that have audible components (such as some bardic performances). This spell does not hamper the
targets' ability to hear other sounds and provides no protection against language-dependent or sonic
spells and effects.
