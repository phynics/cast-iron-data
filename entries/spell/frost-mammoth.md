+++
id = "ref/spell/frost-mammoth"
kind = "spell"
title = "Frost Mammoth"
aon = "SpellDisplay.aspx?ItemName=Frost%20Mammoth"
source_ids = ["adventurers-guide", "people-of-the-north"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "frost_mammoth", path = "json/spells13.json" },
]
access = [
  { who = "ref/rule/aff-beast-riders", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "134"
[[sources]]
publication = "people-of-the-north"
page = "26"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["cold"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 7 },
  { class = "Druid", level = 7 },
  { class = "Oracle", level = 7 },
  { class = "Shaman", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Summoner", level = 6 },
  { class = "Unchained Summoner", level = 6 },
  { class = "Wizard", level = 7 },
]
casting_time = "1 round"
components = "V, S, M (a fragment of mammoth tusk)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "one frost mammoth" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Conjure a rideable snow mammoth that obeys you. Gains 1d6 cold damage at CL 17th.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 6: Summoner, Unchained Summoner\
7: Arcanist, Cleric, Druid, Oracle, Shaman, Sorcerer, Wizard
Casting time: 1 round
Components: V, S, M (a fragment of mammoth tusk)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Effect: one frost mammoth
Subschool: creation
Descriptors: cold
:::

A blast of snow suddenly fills an area with a space of 15 feet, immediately taking the shape of a
woolly mammoth made of snow with tusks of solid ice. The mammoth has statistics identical to those
of a mastodon, except it also has the cold subtype (and thus gains immunity to cold and
vulnerability to fire). The frost mammoth obeys your telepathic commands. It allows you or anyone
you designate to ride it, and it is treated as if combat trained. At 17th level, a frost mammoth you
conjure deals an additional 1d6 points of cold damage with each physical attack.
