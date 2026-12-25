+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/natural-bounty"
kind = "racial_trait"
title = "Natural Bounty"
source_ids = ["wilderness-origins"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "wilderness-origins"
page = "10"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", replaces = ["natural-armor", "spell-like-abilities"] },
]
+++

Some gathlains command natural plants in a different way, with their control increasing as they grow
more powerful. Once per day, a gathlain with this racial trait can cast
_[goodberry](ref/spell/goodberry)_ as a spell-like ability. When the gathlain's character level
reaches 9th, he can cast _[plant growth](ref/spell/plant-growth)_ (overgrowth only) as a spell-like
ability once per day, and at 13th level, he can cast _[heroes' feast](ref/spell/heroes-feast)_ as a
spell-like ability once per day. The gathlain's caster level for these abilities is equal to his
character level.

This replaces the natural armor and spell-like abilities racial traits.
