+++
id = "ref/spell/cloak-of-winds"
kind = "spell"
title = "Cloak of Winds"
aon = "SpellDisplay.aspx?ItemName=Cloak%20of%20Winds"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "cloak_of_winds", path = "json/spells2.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "211"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["air"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Ranger", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Spiritualist", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "1 minute/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Wind shroud: -4 to ranged attacks on the creature. Strong winds can't move the subject.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Arcanist, Bloodrager, Druid, Hunter, Magus, Occultist, Ranger, Sorcerer, Spiritualist, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: one living creature
Descriptors: air
:::

You shroud a creature in a whirling screen of strong, howling wind. The subject is never checked or
blown away by strong winds of windstorm or lesser strength (whether natural or magically created),
and ranged attack rolls against the subject take a -4 penalty. Tiny or smaller creatures must
succeed at a Fortitude save to successfully touch or attack the subject in melee. Failure knocks the
attacker prone and pushes it 5 feet away from the subject per level of the caster. This movement can
pass through the squares of other creatures without affecting them and does not provoke attacks of
opportunity, but the creature takes 3d6 points of nonlethal damage, plus 1d6 if the creature strikes
a solid object that blocks its movement.
