+++
id = "ref/racial-trait/vanara/alternate-racial-traits/change-size"
kind = "racial_trait"
title = "Change Size (Su)"
source_ids = ["blood-of-the-beast"]
section = ["Races", "Vanaras", "Alternate Racial Traits"]
tags = ["alternate", "vanara"]
relations = [
  { kind = "part", target = "ref/race/vanara", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-beast"
page = "28"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/vanara", replaces = ["nimble"], changes = ["humanoid"], note = "The vanara gains the shapeshifter subtype." },
]
+++

One vanara in every 500 is gifted with limited shapeshifting ability. Such a creature can adjust her
size at will. She gains the change shape ability and the shapeshifter subtype. Instead of changing
appearance, she can use change shape to reduce her size category to Small. Her ability scores don't
change, only her size (and thus her weapon damage); normal size penalties and bonuses to AC and CMD
and on attack and skill rolls apply. Changing size or returning to her true size is a full-round
action. This racial trait alters the vanara's type and replaces nimble.
