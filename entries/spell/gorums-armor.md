+++
id = "ref/spell/gorums-armor"
kind = "spell"
title = "Gorum's Armor"
aon = "SpellDisplay.aspx?ItemName=Gorum%27s%20Armor"
source_ids = ["inner-sea-world-guide", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "gorums_armor", path = "json/spells5.json" },
]
access = [
  { who = "ref/faith/gorum", strength = "common" },
]
[[sources]]
publication = "inner-sea-world-guide"
page = "294"
[[sources]]
publication = "gods-and-magic"
page = "17"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M (1 iron spike)"
range = "touch"
effects = [
  { label = "Target", value = "1 suit of metal armor or 1 metal shield" },
]
duration = "10 minutes/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Armor spikes hurt those using natural weapons. Spikes gain +1 at 5th, +2 at 10th.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bloodrager, Cleric, Inquisitor, Magus, Oracle, Shaman, Warpriest
Casting time: 1 standard action
Components: V, S, M (1 iron spike)
Range: touch
Duration: 10 minutes/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: 1 suit of metal armor or 1 metal shield
:::

The targeted suit of armor or shield sprouts thousands of tiny iron spikes like porcupine quills.
These do not harm the armor's wearer (though donning or removing armor under the effects of this
spell takes twice as long), but they act as armor spikes or shield spikes (as appropriate). Any
creature attacking the wearer with natural weapons takes 1 point of piercing damage for each attack
that hits. At 5th level, the spikes gain a +1 enhancement bonus on attack and damage rolls; this
bonus increases to +2 at 10th level. At 15th level, the spikes also gain the anarchic weapon
quality.
