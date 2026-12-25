+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/symbiotic-imbalance"
kind = "racial_trait"
title = "Symbiotic Imbalance"
source_ids = ["legacy-of-the-first-world"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "legacy-of-the-first-world"
page = "8"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", changes = ["normal-speed", "flight"], gives = { speeds = { land = 20, fly = 40 }, fly_maneuverability = "average" } },
]
+++

Occasionally the conditions for a gathlain seed's growth heavily favor the plant portion of its
body, causing more nutrients to go to the building of its vine wings and fewer to developing the
gathlain's legs. These gathlains have larger wings than normal. They have a base speed of 20 feet
and a fly speed of 40 feet (average). This racial trait alters the gathlain's speeds.
