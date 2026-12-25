+++
id = "ref/spell/skyshroud"
kind = "spell"
title = "Skyshroud"
aon = "SpellDisplay.aspx?ItemName=Skyshroud"
source_ids = ["heroes-of-the-darklands"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "skyshroud", path = "json/spells9.json" },
]
[[sources]]
publication = "heroes-of-the-darklands"
page = "9"

[fields]
kind = "spell"
school = "divination"
subschools = ["scrying"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 minute"
components = "V, S, F (a jar of earth from the surface)"
range = "long (400 ft. + 40 ft./level); see text"
effects = [
  { label = "Effect", value = "hemisphere that cannot extend beyond four 10-ft. cubes + one 10-ft. cube/level (S)" },
]
duration = "1 hour/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "A hemisphere shows the true sky above, even indoors. Its light harms creatures weak to light.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Arcanist, Bard, Cleric, Oracle, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 minute
Components: V, S, F (a jar of earth from the surface)
Range: long (400 ft. + 40 ft./level); see text
Duration: 1 hour/level
Saving throw: none
Spell resistance: no
Effect: hemisphere that cannot extend beyond four 10-ft. cubes + one 10-ft. cube/level (S)
Subschool: scrying
:::

The caster designates the area of a hemisphere within the spell's range. If a solid object would
block the creation of the hemisphere (such as a ceiling or wall), the spell instead conforms to the
geometry of the location up to the maximum area of effect for the spell. The hemisphere displays an
image of the sky as it appears directly above where the spell was cast. This effect bypasses natural
impediments, such as rock or stone, that would obstruct the targeted location from the sky.

The image of the sky created by this spell counts as the actual sky for purposes of effects that
require view of the sky, sun, stars, or other features (including for spell preparation or deific
obediences). It does not enable spells or effects that draw effects from the sky (such as call
lightning).

Light created by this effect functions normally and harms creatures vulnerable to bright light or
direct sunlight.
