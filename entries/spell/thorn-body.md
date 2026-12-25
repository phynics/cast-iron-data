+++
id = "ref/spell/thorn-body"
kind = "spell"
title = "Thorn Body"
aon = "SpellDisplay.aspx?ItemName=Thorn%20Body"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "thorn_body", path = "json/spells10.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "248"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 3 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Investigator", level = 3 },
  { class = "Shaman", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Your attackers take 1d6 +1 damage/level.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Alchemist, Investigator\
4: Druid, Hunter, Shaman
Casting time: 1 standard action
Components: V, S, DF
Range: personal
Duration: 1 round/level
Saving throw: none
Spell resistance: no
Target: you
:::

This spell causes spines to grow from your exposed skin, damaging creatures that strike you. Any
creature striking you with a melee weapon, an unarmed strike, or a natural weapon takes 1d6 points
of piercing damage +1 point per caster level (maximum +15). Creatures using melee weapons with reach
are unaffected by this spell. Creatures that successfully grapple you take 2d6 points of piercing
damage +1 point per caster level (maximum +15). In addition, your natural attacks and unarmed
strikes deal an additional 1d6 points of piercing damage.

Thorns created by this spell persist through any new physical shape or form you assume, such as via
wildshape or any polymorph effect.
