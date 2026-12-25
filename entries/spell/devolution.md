+++
id = "ref/spell/devolution"
kind = "spell"
title = "Devolution"
aon = "SpellDisplay.aspx?ItemName=Devolution"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "devolution", path = "json/spells3.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "216"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Red Mantis Assassin", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Summoner", level = 3 },
  { class = "Unchained Summoner", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a chameleon scale)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one eidolon" },
]
duration = "1 round/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Target eidolon temporarily loses 1 evolution +1/five levels.", publication = "advanced-players-guide", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Arcanist, Psychic, Red Mantis Assassin, Sorcerer, Summoner, Unchained Summoner, Wizard
Casting time: 1 standard action
Components: V, S, M (a chameleon scale)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates
Spell resistance: yes
Target: one eidolon
:::

This spell causes an eidolon to lose one evolution plus one additional evolution for every five
caster levels. Evolutions with the highest total cost are lost first. If there is a tie, randomly
determine which is lost. If this spell causes an eidolon to fail to meet the prerequisites for other
evolutions or abilities, those evolutions or abilities are lost as long as this spell persists.
