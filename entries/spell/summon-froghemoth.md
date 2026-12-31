+++
id = "ref/spell/summon-froghemoth"
kind = "spell"
title = "Summon Froghemoth"
aon = "SpellDisplay.aspx?ItemName=Summon%20Froghemoth"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "summon_froghemoth", path = "json/spells16.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/summon-natures-ally-9" },
]
[[sources]]
publication = "ultimate-magic"
page = "240"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Druid", level = 9 },
]
casting_time = "1 round"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "one summoned creature" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 9: Druid
Casting time: 1 round
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Effect: one summoned creature
Subschool: summoning
:::

This spell functions as [summon nature's ally IX](ref/spell/summon-natures-ally-9), except you
summon a [froghemoth](ref/monster/froghemoth).
