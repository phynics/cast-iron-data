+++
id = "ref/spell/air-of-authority"
kind = "spell"
title = "Air of Authority"
aon = "SpellDisplay.aspx?ItemName=Air%20of%20Authority"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "air_of_authority", path = "json/spells.json" },
]
access = [
  { name = "Taldan", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "218"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Bard", level = 3 },
  { class = "Medium", level = 3 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Creatures believe you are their direct superior. Each creature may disbelieve it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Bard, Medium, Mesmerist, Skald\
5: Psychic
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
Subschool: glamer
:::

> _The following spell is available to the indicated race or ethnicity: Taldan_

You gain an unmistakable air of authority, which clouds creatures' minds and causes them to believe
that you are their direct superior. Each creature with whom you attempt to leverage your newfound
authority receives a Will save to disbelieve the illusion. Otherwise, it treats you as it would its
direct superior. Creatures with different direct superiors see you in different ways, which can
potentially lead to conflicts that allow additional saving throws (for instance, if a cook sees you
as the head chef, he might be quite perplexed to see the vizier treating you as if you were the
king).
