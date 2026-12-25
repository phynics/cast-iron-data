+++
id = "ref/spell/locate-object"
kind = "spell"
title = "Locate Object"
aon = "SpellDisplay.aspx?ItemName=Locate%20Object"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "locate_object", path = "json/spells6.json" },
]
[[sources]]
publication = "core-rulebook"
page = "305"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Oracle", level = 3 },
  { class = "Psychic", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Spiritualist", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, F/DF (a forked twig)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Area", value = "circle, centered on you, with a radius of 400 ft. + 40 ft./level" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Senses direction toward object (specific or type).", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Arcanist, Bard, Medium, Mesmerist, Occultist, Psychic, Skald, Sorcerer, Wizard\
3: Cleric, Inquisitor, Oracle, Spiritualist, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, F/DF (a forked twig)
Range: long (400 ft. + 40 ft./level)
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Area: circle, centered on you, with a radius of 400 ft. + 40 ft./level
:::

You sense the direction of a well-known or clearly visualized object. You can search for general
items, in which case you locate the nearest of its kind if more than one is within range. Attempting
to find a certain item requires a specific and accurate mental image; if the image is not close
enough to the actual object, the spell fails. You cannot specify a unique item unless you have
observed that particular item firsthand (not through divination).

The spell is blocked by even a thin sheet of lead. Creatures cannot be found by this spell.
Polymorph any object and nondetection fool it.
