+++
id = "ref/carried/advanced-race-guide/races/samsarans/alternate-racial-traits/mystic-past-life-su"
kind = "racial_trait"
title = "Mystic Past Life (Su)"
source_ids = ["advanced-race-guide"]
section = ["Races", "Samsarans", "Alternate Racial Traits"]
tags = ["alternate", "samsaran"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Samsarans/Alternate Racial Traits/Mystic Past Life (Su)", path = "advanced_race_guide/racial_trait/samsaran/mystic_past_life_su.json" },
]
relations = [
  { kind = "part", target = "ref/race/samsaran", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "198"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/samsaran", replaces = ["shards-of-the-past"] },
]
+++

You can add spells from another spellcasting class to the spell list of your current spellcasting
class. You add a number of spells equal to 1 + your spellcasting class's key ability score bonus
(Wisdom for clerics, and so on). The spells must be the same type (arcane or divine) as the
spellcasting class you're adding them to. For example, you could add
_[divine power](ref/spell/divine-power)_ to your druid class spell list, but not to your wizard
class spell list because _[divine power](ref/spell/divine-power)_ is a divine spell. These spells do
not have to be spells you can cast as a 1st-level character. The number of spells granted by this
ability is set at 1st level. Changes to your ability score do not change the number of spells
gained. This racial trait replaces shards of the past.
