+++
id = "ref/carried/advanced-race-guide/races/halflings/alternate-racial-rules/alternate-racial-traits/polyglot"
kind = "racial_trait"
title = "Polyglot"
source_ids = ["advanced-race-guide"]
section = ["Races", "Halflings", "Alternate Racial Rules", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Halflings/Alternate Racial Rules/Alternate Racial Traits/Polyglot", path = "advanced_race_guide/racial_trait/halfling/polyglot.json" },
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
  { race = "ref/race/halfling", replaces = ["keen-senses"], changes = ["languages"], gives = { languages = ["Common", "Halfling", "any one other language"] } },
]
+++

Some halflings, especially those who spend a lot of time traveling, develop a talent for learning
new languages. These halflings gain a +2 racial bonus on Linguistics checks, and it is always a
class skill for them. Halflings with this racial trait also begin play with the ability to speak
Common, Halfling, and any one other language of their choice (except for secret languages, such as
Druidic) in addition to bonus languages due to high Intelligence. They still gain the normal list of
halfling bonus languages. This racial trait replaces keen senses and alters the halfling language
racial trait.
