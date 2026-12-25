+++
id = "ref/spell/rally-point"
kind = "spell"
title = "Rally Point"
aon = "SpellDisplay.aspx?ItemName=Rally%20Point"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rally_point", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "237"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "good", "mind-affecting"]
levels = [
  { class = "Paladin", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "5 ft."
effects = [
  { label = "Area", value = "one 5-ft. square" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Square gives good creatures bonuses.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Paladin
Casting time: 1 standard action
Components: V, S, DF
Range: 5 ft.
Duration: 1 minute/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Area: one 5-ft. square
Subschool: compulsion
Descriptors: emotion, good, mind-affecting
:::

You create a spot that has the power to briefly hearten any good creature who comes into contact
with it. A good creature who enters this square (even if simply as part of its normal move) gains a
+2 morale bonus on attacks, saving throws, and 2 temporary hit points per caster level for 1 round.
Nongood creatures gain no benefit from this spell. A creature cannot benefit more than once from the
same casting of this spell.
