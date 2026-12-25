+++
id = "ref/spell/fire-of-judgment"
kind = "spell"
title = "Fire of Judgment"
aon = "SpellDisplay.aspx?ItemName=Fire%20of%20Judgment"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fire_of_judgment", path = "json/spells4.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "221"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Paladin", level = 3 },
]
casting_time = "1 swift action"
components = "V, S"
range = "special; see text"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "1 round/level"
saving_throw = "Will partial"
spell_resistance = "yes"
summary = { text = "Smited creature takes damage when it attacks.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Paladin
Casting time: 1 swift action
Components: V, S
Range: special; see text
Duration: 1 round/level
Saving throw: Will partial
Spell resistance: yes
Target: one creature
:::

After casting this spell, the next creature you attack using your smite evil class ability is
engulfed in flames of positive energy. At the start of its turn, the target takes 1d6 points of
damage, and takes an additional 1d6 points of damage each time it attacks a creature other than you.
If the creature is an outsider with the evil subtype, an evil-aligned dragon, or an undead creature
this damage increases to 1d10. With a successful saving throw, a creature is affected by this spell
for only 1 round. This damage is divine in nature and bypasses any DR the creature possesses.
