+++
id = "ref/racial-trait/aphorite/alternate-racial-traits/planar-envoy"
kind = "racial_trait"
title = "Planar Envoy"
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
  { race = "ref/race/aphorite", replaces = ["skilled"], changes = ["languages"], gives = { languages = ["Common", "either Abyssal, Aquan, Auran, Celestial, Ignan, Infernal, or Terran"], bonus_languages_any = true } },
]
+++

Reflecting their original role as translators and intermediaries, some aphorites are especially
skilled at communication. Aphorites with this racial trait begin play speaking Common and either
Abyssal, Aquan, Auran, Celestial, Ignan, Infernal, or Terran. Aphorites with this racial trait and a
high Intelligence score can choose any languages at character creation (except for secret languages,
such as Druidic). They learn two languages rather than one each time they gain a rank in
Linguistics. This racial trait modifies languages and replaces skilled.
