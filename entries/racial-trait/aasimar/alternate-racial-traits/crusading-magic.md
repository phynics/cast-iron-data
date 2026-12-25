+++
id = "ref/racial-trait/aasimar/alternate-racial-traits/crusading-magic"
kind = "racial_trait"
title = "Crusading Magic"
source_ids = ["inner-sea-races"]
section = ["Races", "Aasimars", "Alternate Racial Traits"]
tags = ["alternate", "aasimar"]
relations = [
  { kind = "part", target = "ref/race/aasimar", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "214"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/aasimar", replaces = ["skilled", "spell-like-ability"] },
]
+++

Many aasimars feel obligated to train to defend the world against fiends such as the invaders from
the Worldwound. These aasimars gain a +2 racial bonus on caster level checks to overcome spell
resistance and on Knowledge (planes) checks. This racial trait replaces the skilled and spell-like
ability racial traits.
