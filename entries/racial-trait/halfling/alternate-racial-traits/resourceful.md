+++
id = "ref/racial-trait/halfling/alternate-racial-traits/resourceful"
kind = "racial_trait"
title = "Resourceful"
source_ids = ["horror-adventures"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "41"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["sure-footed", "weapon-familiarity"] },
]
+++

Halflings with this trait do not take any penalties for using improvised weapons. This trait counts
as the [Catch Off Guard](ref/feat/catch-off-guard) or [Throw Anything](ref/feat/throw-anything)
feats for the purpose of qualifying for feats. This racial talent replaces sure-footed and weapon
familiarity.
