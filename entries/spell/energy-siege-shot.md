+++
id = "ref/spell/energy-siege-shot"
kind = "spell"
title = "Energy Siege Shot"
aon = "SpellDisplay.aspx?ItemName=Energy%20Siege%20Shot"
source_ids = ["ultimate-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "energy_siege_shot", path = "json/spells4.json" },
]
[[sources]]
publication = "ultimate-combat"
page = "228"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Occultist", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Summoner", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "10 minutes"
components = "V, S, M (a ball of pitch)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one Large siege engine" },
]
duration = "10 minutes/level"
saving_throw = "Fortitude negates (harmless, object)"
spell_resistance = "yes (harmless, object)"
summary = { text = "A Large siege engine deals energy damage that you designate with other effects depending on the type of energy you choose.", publication = "ultimate-combat", page = "219" }
+++

::: statblock
title = "Spell statistics"
School: transmutation \[variable\]
Level: 5: Arcanist, Occultist, Sorcerer, Summoner, Wizard
Casting time: 10 minutes
Components: V, S, M (a ball of pitch)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: Fortitude negates (harmless, object)
Spell resistance: yes (harmless, object)
Target: one Large siege engine
:::

This spell transforms any ammunition fired by the target ranged siege engine into ammunition made of
pure energy. When casting the spell, the caster picks a one of the following energy types: acid,
cold, electricity, fire, sonic, or force. The ammunition within the siege weapon now deals that type
of energy damage on a hit, though the amount of damage dealt by the ammunition does not change, nor
does it change any of the other effects of the ammunition. Unlike other forms of energy damage, this
energy damage does full damage to objects. Based on the type of energy the caster chose while
casting, the ammunition also gains one of the following effects.

_Acid:_ The ammunition deals half its damage in a splash to all creatures and unattended objects
within 15 feet of the target hit by the siege engine. Creatures can halve the splash damage with a
Reflex saving throw. The DC of the splash is the same as the DC of the spell.

_Cold:_ The ammunition creates an ice sheen within a 20-foot-radius burst around the target of the
siege engine's attack. That sheen lasts 1d6 rounds. Creatures within the ice sheen are entangled.
Any creature within the area of the ice sheen at the start of its turn takes 2d6 cold damage.

_Electricity:_ Creatures hit by the siege engine attack or within 15 feet of the attack are
staggered for 1 round.

_Fire:_ Creatures and wood objects within 15 feet of the attack may catch on fire.

_Sonic:_ Creatures hit by the attack or within 20 feet of the attack must succeed at a Fortitude
saving throw or be deafened for one hour. The DC of this effect is the same as the spell DC.

_Force:_ No extra effect.
