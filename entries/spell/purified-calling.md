+++
id = "ref/spell/purified-calling"
kind = "spell"
title = "Purified Calling"
aon = "SpellDisplay.aspx?ItemName=Purified%20Calling"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "purified_calling", path = "json/spells15.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "237"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Summoner", level = 4 },
  { class = "Unchained Summoner", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a stick of incense)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Eidolon summoned is fully healed.", publication = "advanced-players-guide", page = "199" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Summoner, Unchained Summoner
Casting time: 1 standard action
Components: V, S, M (a stick of incense)
Range: personal
Duration: 1 minute
Saving throw: none
Spell resistance: no
Target: you
Subschool: healing
:::

Your eidolon is restored to full health when you summon it. Upon casting this spell, you must
immediately begin the ritual to summon your eidolon. Upon completion of the ritual, your eidolon
appears at full hit points and without any damage or penalties to its ability scores, regardless of
its previous condition. In addition, any temporary negative conditions affecting your eidolon are
immediately removed. Permanent conditions and ability drain are not affected by this spell.
