+++
id = "ref/spell/murderous-crow"
kind = "spell"
title = "Murderous Crow"
aon = "SpellDisplay.aspx?ItemName=Murderous%20Crow"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "murderous_crow", path = "json/spells7.json" },
]
access = [
  { who = "ref/race/orc", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "221"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Antipaladin", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Summoner", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 round"
components = "V, S, F (a crow's feather)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "one crow" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Conjure a vicious crow that steals and blinds. Its blinding lasts 1d4 days.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration \[see text\]
Level: 1: Antipaladin, Arcanist, Cleric, Oracle, Paladin, Sorcerer, Summoner, Warpriest, Witch, Wizard
Casting time: 1 round
Components: V, S, F (a crow's feather)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Effect: one crow
Subschool: summoning
:::

> _The following spell is available to the indicated race or ethnicity: [Orc](ref/race/orc)_

You conjure a supernaturally vicious and clever crow to watch over you on the battlefield. Choose
one of the following templates; the crow has that template and this spell gains the descriptor
listed in parentheses: [celestial](ref/template/celestial) (good), [entropic](ref/template/entropic)
(chaotic), [fiendish](ref/template/fiendish) (evil), or [resolute](ref/template/resolute) (lawful).
In addition to its normal abilities, the crow gains the [Improved Steal](ref/feat/improved-steal)
feat as a bonus feat and gains an eye rake attack. If both of its claw attacks hit the same living
foe in a single round, that foe must succeed at a DC 13 Reflex save or be
[blinded](ref/misc/blinded) as the bird scratches and tears at the foe's eyes. The blindness lasts
for 1d4 days or until healed with [remove blindness](ref/spell/remove-blindness-deafness).

If the focus leaves your possession, the crow vanishes and the spell ends.
