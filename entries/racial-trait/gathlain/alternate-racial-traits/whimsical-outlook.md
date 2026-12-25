+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/whimsical-outlook"
kind = "racial_trait"
title = "Whimsical Outlook"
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
  { race = "ref/race/gathlain", replaces = ["spell-like-abilities"] },
]
+++

Some gathlains can use their unusual mentality as a defense against efforts to control their minds.
Once per day when a gathlain with this trait attempts a Will saving throw, he can roll the saving
throw twice and use the better result. He must decide to use this ability before attempting the
saving throw.

This replaces the spell-like abilities racial trait.
