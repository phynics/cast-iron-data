+++
id = "ref/racial-trait/aphorite/alternate-racial-traits/eternal-smith"
kind = "racial_trait"
title = "Eternal Smith"
source_ids = ["plane-hoppers-handbook"]
section = ["Races", "Aphorites", "Alternate Racial Traits"]
tags = ["alternate", "aphorite"]
relations = [
  { kind = "part", target = "ref/race/aphorite", label = "alternate" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "14"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/aphorite", replaces = ["spell-like-ability"] },
]
+++

Some aphorites retain knowledge of the techniques axiomites used to create arms to defend Axis.
Aphorites with this racial trait choose either Craft (armor), Craft (bows), or Craft (weapons). When
crafting items with the chosen skill, aphorites with this racial trait use the item's gp value as
its sp value when determining crafting progress (they do not multiply the item's gp cost by 10 to
determine its sp cost). This racial trait replaces the spell-like ability racial trait.
