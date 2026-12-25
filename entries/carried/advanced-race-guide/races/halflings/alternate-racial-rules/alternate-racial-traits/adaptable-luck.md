+++
id = "ref/carried/advanced-race-guide/races/halflings/alternate-racial-rules/alternate-racial-traits/adaptable-luck"
kind = "racial_trait"
title = "Adaptable Luck"
source_ids = ["advanced-race-guide"]
section = ["Races", "Halflings", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Halflings/Alternate Racial Rules/Alternate Racial Traits/Adaptable Luck", path = "advanced_race_guide/racial_trait/halfling/adaptable_luck.json" },
]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "62"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["halfling-luck"] },
]
+++

Some halflings have greater control over their innate luck. This ability gives them more options for
how they can apply their good fortune from day to day, but also narrows its scope. Three times per
day, a halfling can gain a +2 luck bonus on an ability check, attack roll, saving throw, or skill
check. If halflings choose to use the ability before they make the roll or check, they gain the full
+2 bonus; if they choose to do so afterward, they only gain a +1 bonus. Using adaptive luck in this
way is not an action. This racial trait replaces halfling luck.
