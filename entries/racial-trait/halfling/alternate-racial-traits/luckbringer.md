+++
id = "ref/racial-trait/halfling/alternate-racial-traits/luckbringer"
kind = "racial_trait"
title = "Luckbringer"
source_ids = ["legacy-of-dragons"]
section = ["Races", "Halflings", "Draconic Racial Traits", "Alternate Racial Traits"]
tags = ["alternate", "halfling"]
relations = [
  { kind = "part", target = "ref/race/halfling", label = "alternate" },
]
[[sources]]
publication = "legacy-of-dragons"
page = "11"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/halfling", replaces = ["halfling-luck"] },
]
+++

**Race Point (RP) cost:** 2 RP

Halflings with this trait learn to share their luck with others much in the way a gold dragon can
imbue objects with good fortune. Once per day as a standard action, a halfling with this trait can
confer good luck on a single nonmagical token (such as a button or a ring). Any creature carrying
this token gains a +1 luck bonus on Will saves. This effect lasts for 1 hour. This trait replaces
lucky.
