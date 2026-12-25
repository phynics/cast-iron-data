+++
id = "ref/spell/hideous-laughter"
kind = "spell"
title = "Hideous Laughter"
aon = "SpellDisplay.aspx?ItemName=Hideous%20Laughter"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hideous_laughter", path = "json/spells5.json" },
]
[[sources]]
publication = "core-rulebook"
page = "296"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 1 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 1 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (tiny fruit tarts and a feather)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature; see text" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Subject loses actions for 1 round/level.", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Bard, Mesmerist, Skald\
2: Arcanist, Medium, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (tiny fruit tarts and a feather)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one creature; see text
Subschool: compulsion
Descriptors: mind-affecting
:::

This spell afflicts the subject with uncontrollable laughter. It collapses into gales of manic
laughter, falling prone. The subject can take no actions while laughing, but is not considered
helpless. After the spell ends, it can act normally. On the creature's next turn, it may attempt a
new saving throw to end the effect. This is a full round action that does not provoke attacks of
opportunity. If this save is successful, the effect ends. If not, the creature continues laughing
for the entire duration.

A creature with an Intelligence score of 2 or lower is not affected. A creature whose type is
different from the caster's receives a +4 bonus on its saving throw, because humor doesn't
"translate" well.
