+++
id = "ref/spell/collaborative-thaumaturgy"
kind = "spell"
title = "Collaborative Thaumaturgy"
aon = "SpellDisplay.aspx?ItemName=Collaborative%20Thaumaturgy"
source_ids = ["pathfinder-society-primer"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "collaborative_thaumaturgy", path = "json/spells2.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-primer"
page = "12"

[fields]
kind = "spell"
school = "universal"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 immediate action"
components = "V, S, F (a bronze tuning fork)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Add a metamagic feat to an ally's spell for free. Stacked castings allow better feats.", written = true }
+++

::: statblock
title = "Spell statistics"
School: universal
Level: 3: Arcanist, Bard, Cleric, Druid, Hunter, Magus, Oracle, Skald, Sorcerer, Summoner, Unchained Summoner, Warpriest, Witch, Wizard
Casting time: 1 immediate action
Components: V, S, F (a bronze tuning fork)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: one creature
:::

You tap into the magical resonance between you and your allies to enhance one another's magic. Cast
this spell when an ally casts a spell at least 1 level lower than the highest-level spell she can
cast. The ally casts her spell as if one of the following metamagic feats were applied to it without
increasing the spell level or casting time: [Enlarge Spell](ref/feat/enlarge-spell),
[Extend Spell](ref/feat/extend-spell), [Silent Spell](ref/feat/silent-spell), or
[Still Spell](ref/feat/still-spell). If the ally is the target of two collaborative thaumaturgy
spells when casting a spell, the ally can instead apply the [Empower Spell](ref/feat/empower-spell)
metamagic feat to a spell at least 2 levels lower than the highest-level spell she can cast.
Finally, if the ally is the target of three collaborative thaumaturgy spells when casting a spell,
she can instead apply the [Maximize Spell](ref/feat/maximize-spell) or
[Widen Spell](ref/feat/widen-spell) metamagic feat to a spell at least 3 levels lower than the
highest-level spell she can cast. You can't target yourself with collaborative thaumaturgy.
