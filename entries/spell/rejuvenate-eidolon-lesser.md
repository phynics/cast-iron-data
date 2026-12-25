+++
id = "ref/spell/rejuvenate-eidolon-lesser"
kind = "spell"
title = "Lesser Rejuvenate Eidolon"
aon = "SpellDisplay.aspx?ItemName=Rejuvenate%20Eidolon%2C%20Lesser"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rejuvenate_eidolon_lesser", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "238"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Summoner", level = 1 },
  { class = "Unchained Summoner", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M (a drop of your blood)"
range = "touch"
effects = [
  { label = "Target", value = "eidolon touched" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Eidolon cured 1d10 damage +1/level (max +5).", publication = "advanced-players-guide", page = "199" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Summoner, Unchained Summoner
Casting time: 1 standard action
Components: V, S, M (a drop of your blood)
Range: touch
Target: eidolon touched
Duration: instantaneous
Saving throw: none
Spell resistance: no
Subschool: healing
:::

By laying your hand upon an eidolon, you cause its wounds to close and its form to solidify. This
spell cures 1d10 points of damage +1 point per caster level (maximum +5).
