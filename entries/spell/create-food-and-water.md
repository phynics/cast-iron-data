+++
id = "ref/spell/create-food-and-water"
kind = "spell"
title = "Create Food and Water"
aon = "SpellDisplay.aspx?ItemName=Create%20Food%20and%20Water"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "create_food_and_water", path = "json/spells12.json" },
]
[[sources]]
publication = "core-rulebook"
page = "261"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Cleric", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Shaman", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "10 minutes"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "food and water to sustain three humans or one horse/level for 24 hours" },
]
duration = "24 hours; see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Feeds three humans (or one horse)/level.", publication = "core-rulebook", page = "227" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Cleric, Occultist, Oracle, Shaman, Warpriest
Casting time: 10 minutes
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 24 hours; see text
Saving throw: none
Spell resistance: no
Effect: food and water to sustain three humans or one horse/level for 24 hours
Subschool: creation
:::

The food that this spell creates is simple fare of your choice-highly nourishing, if rather bland.
Food so created decays and becomes inedible after 24 hours, although it can be kept fresh for
another 24 hours by casting a [purify food and drink](ref/spell/purify-food-and-drink) spell on it.
The water created by this spell is just like clean rain water, and it doesn't go bad as the food
does.
