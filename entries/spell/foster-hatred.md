+++
id = "ref/spell/foster-hatred"
kind = "spell"
title = "Foster Hatred"
aon = "SpellDisplay.aspx?ItemName=Foster%20Hatred"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "foster_hatred", path = "json/spells13.json" },
]
[[sources]]
publication = "occult-adventures"
page = "172"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion"]
levels = [
  { class = "Antipaladin", level = 4 },
  { class = "Inquisitor", level = 5 },
  { class = "Mesmerist", level = 5 },
  { class = "Psychic", level = 6 },
  { class = "Spiritualist", level = 5 },
]
casting_time = "1 standard action"
components = "S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "any number of living creatures, no two of which can be more than 30 ft. apart" },
]
duration = "1 hour/level (D)"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Cause creatures to hate one type of creature.", publication = "occult-adventures", page = "145" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Antipaladin\
5: Inquisitor, Mesmerist, Spiritualist\
6: Psychic
Casting time: 1 standard action
Components: S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level (D)
Saving throw: Will negates
Spell resistance: yes
Target: any number of living creatures, no two of which can be more than 30 ft. apart
Subschool: compulsion
Descriptors: emotion
:::

You build upon your targets' innate prejudice, stoking it from a simmer to the full flame of hatred.
Choose a creature type (if you choose humanoid or outsider, you must also choose a subtype). Targets
who hold no ill will toward and have a completely positive opinion of the chosen creatures
automatically succeed at their saving throws, while targets with a particular hatred toward the
chosen creature (such as the dwarf's hatred racial ability) take a -4 penalty on their saving
throws. Targets that fail their saving throws become hostile toward all creatures of the chosen type
and never treat them as allies for the spell's duration. Affected creatures take everything
creatures of the chosen type do in the worst possible light.

Since most creatures don't hold ill-will toward their own race, you can use foster hatred toward a
smaller subset of creatures of your chosen type, such as worshipers of Shelyn, in order to focus the
hatred onto your chosen targets.
