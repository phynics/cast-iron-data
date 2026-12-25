+++
id = "ref/spell/commune-with-birds"
kind = "spell"
title = "Commune with Birds"
aon = "SpellDisplay.aspx?ItemName=Commune%20with%20Birds"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "commune_with_birds", path = "json/spells12.json" },
]
access = [
  { who = "ref/race/tengu", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "167"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "10 minutes; see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Ask a question and learn what local birds know. Birds answer over 10 minutes.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Druid, Hunter, Ranger\
2: Arcanist, Bard, Mesmerist, Psychic, Shaman, Skald, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 10 minutes; see text
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Tengus](ref/race/tengu) have access to the following spell._

You utter a question in the form of a low-pitched bird call that can be heard up to a mile away, and
can understand the responses given by birds in the area. Over the next 10 minutes, the birds reply
as if you had asked them the question using [speak with animals](ref/spell/speak-with-animals),
giving you a general consensus answer to the question based on their knowledge. For example, you
could ask if there is drinkable water in the area, the location of predators or other creatures,
directions to a mountaintop or other natural feature, and so on, and the local bird communities
would answer to the best of their ability.

If there are no birds in range, the spell has no effect and you do not get a response. Any creature
using speak with animals (or a similar ability) who hears this bird call can understand your
question, though it may not be able to reply in a way you can hear.
