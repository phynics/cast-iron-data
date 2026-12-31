+++
id = "ref/spell/ice-spears"
kind = "spell"
title = "Ice Spears"
aon = "SpellDisplay.aspx?ItemName=Ice%20Spears"
source_ids = ["pathfinder-67-the-snows-of-summer", "inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ice_spears", path = "json/spells5.json" },
]
access = [
  { name = "Irrisen", strength = "common" },
]
[[sources]]
publication = "pathfinder-67-the-snows-of-summer"
page = "72"
[[sources]]
publication = "inner-sea-magic"
page = "57"

[fields]
kind = "spell"
school = "conjuration"
descriptors = ["cold"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a small stalagmite-shaped crystal)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "1 ice spear/4 levels" },
]
duration = "instantaneous"
saving_throw = "Reflex half and see below"
spell_resistance = "no"
summary = { text = "Ice spears deal 2d6 piercing, 2d6 cold, and trip. One spear per 4 caster levels.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Arcanist, Druid, Hunter, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a small stalagmite-shaped crystal)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Reflex half and see below
Spell resistance: no
Effect: 1 ice spear/4 levels
Descriptors: cold
:::

Favored by the spellcasters of Irrisen, this potent spell can disrupt spellcasters, topple enemies,
and break even seemingly unstoppable charges.

One or more giant spears of ice lance up out of the ground. Each stalagmite-like icicle affects a
5-foot square and tapers to a height of 10 feet. You may cause a number of ice spears equal to one
spear for every 4 caster levels you possess to burst from the ground. A creature that occupies a
square from which a spear extends (or that is within 10 feet of the ground below) takes 2d6 points
of piercing damage and 2d6 points of cold damage per square-creatures that take up more than 1
square can be hit by multiple spears if your caster level is high enough. The explosive growth can
also trip foes. When the spears erupt from the ground, they attempt a combat maneuver check to trip
any targets that take damage from the spears, with a total bonus equal to your caster level plus
your Intelligence, Wisdom, or Charisma modifier, whichever is highest. Each additional ice spear
beyond the first that strikes a single foe grants a +10 bonus on this combat maneuver check. If the
check is successful, the ice spears knock the foe prone. A successful Reflex save halves the damage
and prevents the trip attempt.

If you cast this spell upon an area covered with ice or snow, such as a glacier, frozen lake, or
snow-covered field, the spears strike with additional force. Saves against the effect take a -2
penalty, and the spell effect gains a +4 bonus on the combat maneuver check to trip foes.

Ice spears created by this spell remain after they do their damage. They melt as normal depending on
the surrounding environment. They no longer damage foes in their square, but can provide cover. An
ice spear has [hardness](ref/rule/breaking-things#sec-smashing-an-object) 5 and 30 hit points.
