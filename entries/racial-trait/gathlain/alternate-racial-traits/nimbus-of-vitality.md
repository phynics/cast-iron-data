+++
id = "ref/racial-trait/gathlain/alternate-racial-traits/nimbus-of-vitality"
kind = "racial_trait"
title = "Nimbus of Vitality"
source_ids = ["inner-sea-races"]
section = ["Races", "Gathlains", "Alternate Racial Traits"]
tags = ["alternate", "gathlain"]
relations = [
  { kind = "part", target = "ref/race/gathlain", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gathlain", replaces = ["spell-like-abilities"] },
]
+++

Gathlains sometimes retain a powerful connection to the First World, which allows them to channel
life-giving energy. As a standard action once per day, they can surround themselves in an aura that
affects them as _[faerie fire](ref/spell/faerie-fire)_ and grants fast healing 2. The nimbus lasts
for 3 rounds plus 1 additional round per 2 character levels the gathlain possesses. This racial
trait replaces the spell-like ability racial trait.
