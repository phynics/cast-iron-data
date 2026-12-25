+++
id = "ref/racial-trait/strix/alternate-racial-traits/cautious-brawler"
kind = "racial_trait"
title = "Cautious Brawler"
source_ids = ["inner-sea-races"]
section = ["Races", "Strix", "Alternate Racial Traits"]
tags = ["alternate", "strix"]
relations = [
  { kind = "part", target = "ref/race/strix", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "216"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/strix", replaces = ["hatred", "suspicious"] },
]
+++

Because strix are careful to avoid injuring other strix even when they fight with each other, they
develop a talent for fighting without causing lasting harm. They gain a +1 racial bonus on damage
rolls when dealing nonlethal damage and take no attack penalty when dealing nonlethal damage with a
lethal weapon. This racial trait replaces hatred and suspicious.
