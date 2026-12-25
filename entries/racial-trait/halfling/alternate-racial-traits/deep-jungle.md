+++
id = "ref/racial-trait/halfling/alternate-racial-traits/deep-jungle"
kind = "racial_trait"
title = "Deep Jungle"
source_ids = ["horror-adventures"]
section = ["Races", "Halflings", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "40"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["sure-footed", "weapon-familiarity"], changes = ["languages"], gives = { languages = ["Halfling"] } },
]
+++

Some reclusive halfling tribes flourish in tropical locales. These halflings begin play speaking
only Halfling (in addition to any additional languages gained from having a high Intelligence
score), rather than Common and Halfling. They gain a +2 racial bonus on Survival checks and are
proficient with blowguns. In addition, they have the poison use ability (they never risk poisoning
themselves accidentally). This racial trait alters halflings' languages and replaces sure-footed and
weapon familiarity.
