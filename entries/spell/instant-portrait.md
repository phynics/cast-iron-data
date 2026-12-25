+++
id = "ref/spell/instant-portrait"
kind = "spell"
title = "Instant Portrait"
aon = "SpellDisplay.aspx?ItemName=Instant%20Portrait"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "instant_portrait", path = "json/spells14.json" },
]
access = [
  { who = "ref/rule/aff-rebels", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "176"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Summoner", level = 1 },
  { class = "Unchained Summoner", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Effect", value = "a monochromatic illustration up to 1 square foot in area" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Touch a surface to paint a likeness of a creature. One color, up to 1 square foot.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Arcanist, Bard, Cleric, Inquisitor, Mesmerist, Occultist, Oracle, Psychic, Skald, Sorcerer, Summoner, Unchained Summoner, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Effect: a monochromatic illustration up to 1 square foot in area
Subschool: creation
:::

You touch a surface and produce a painted portrait of either yourself or a creature you can see
without needing to attempt a Craft (painting) check. The surface to be affected must be relatively
flat, such as a piece of paper or a wall. The image can be any color of your choice, but is
monochromatic. While it is of too poor a quality to sell, it is otherwise accurate enough to
recognize the subject or to serve as a target for the enter image spell. The portrait reflects your
perception of the creature depicted, including any disguises, magical or mundane, that the subject
is wearing at the time of the painting's creation. The portrait is only as durable as normal paint
and can be removed by mundane means.
