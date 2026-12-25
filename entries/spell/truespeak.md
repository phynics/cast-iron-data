+++
id = "ref/spell/truespeak"
kind = "spell"
title = "Truespeak"
aon = "SpellDisplay.aspx?ItemName=Truespeak"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "truespeak", path = "json/spells10.json" },
]
access = [
  { who = "ref/race/aasimar", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "89"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 4 },
  { class = "Cleric", level = 6 },
  { class = "Mesmerist", level = 4 },
  { class = "Oracle", level = 6 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 6 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Speak with and understand any creature with a mind. Language effects work on them too.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 4: Bard, Mesmerist, Skald\
5: Arcanist, Psychic, Sorcerer, Witch, Wizard\
6: Cleric, Oracle, Warpriest
Casting time: 1 standard action
Components: V
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Aasimars](ref/race/aasimar) have access to the following spell._

You can communicate with any creature that is not mindless. As long as you can be heard, your speech
is understandable to all creatures, each of which hears you as though you were conversing in its
language or other natural mode of communication, and you hear their responses as though in your own
native language. You may ask questions and receive answers, though this spell does not make
creatures more friendly or cooperative than normal, and non-sentient creatures may give limited
responses. While using truespeak, your language-dependent effects can affect any creature that is
not mindless.
