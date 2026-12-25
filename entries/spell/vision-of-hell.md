+++
id = "ref/spell/vision-of-hell"
kind = "spell"
title = "Vision of Hell"
aon = "SpellDisplay.aspx?ItemName=Vision%20of%20Hell"
source_ids = ["ultimate-magic", "book-of-the-damned-volume-1-princes-of-darkness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vision_of_hell", path = "json/spells11.json" },
]
access = [
  { name = "Diabolists", strength = "common" },
]
[[sources]]
publication = "ultimate-magic"
page = "248"
[[sources]]
publication = "book-of-the-damned-volume-1-princes-of-darkness"
page = "47"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
descriptors = ["evil", "fear"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, M (a pinch of brimstone)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "50-ft.-radius emanation" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates"
spell_resistance = "no"
summary = { text = "Illusory hellscape makes creatures shaken.", publication = "ultimate-magic", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Arcanist, Bloodrager, Bard, Cleric, Mesmerist, Occultist, Oracle, Psychic, Red Mantis Assassin, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, M (a pinch of brimstone)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 minute/level (D)
Saving throw: Will negates
Spell resistance: no
Effect: 50-ft.-radius emanation
Subschool: glamer
Descriptors: evil, fear
:::

You overlay a realistic illusion of a terrifying hellscape upon an area. Structures, equipment, and
creatures within the area are not hidden, though environmental features take on an infernal
appearance. While you are prepared for these images and are not affected by them, any other creature
within the area must make a Will save or become shaken and also take a -2 penalty on saves versus
fear effects; the fear and penalty persists as long as the creature remains in the area. Devils and
any lawful evil creatures suffer no negative effects from this spell.
