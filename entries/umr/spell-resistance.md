+++
id = "ref/umr/spell-resistance"
kind = "rule"
title = "Spell Resistance"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "spell_resistance", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "299"
[[sources]]
publication = "bestiary-6"
page = "298"
[[sources]]
publication = "bestiary"
page = "304"
[[sources]]
publication = "bestiary-2"
page = "301"
[[sources]]
publication = "bestiary-3"
page = "299"
[[sources]]
publication = "bestiary-4"
page = "299"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Direct spells need a caster level check vs. its SR. 1d20 + CL must meet SR; saves still apply.", written = true }
+++

## Spell Resistance (Ex)

A creature with spell resistance can avoid the effects of spells and
[spell-like abilities](ref/umr/spell-like-abilities) that directly affect it. To determine if a
spell or spell-like ability works against a creature with spell resistance, the caster must attempt
a caster level check (1d20 + caster level). If the result equals or exceeds the creature's spell
resistance, the spell works normally, although the creature is still allowed a saving throw.

**Format:** SR 18

**Location:** Defensive Abilities
