+++
id = "ref/racial-trait/kitsune/alternate-racial-traits/superior-shapeshifter"
kind = "racial_trait"
title = "Superior Shapeshifter"
source_ids = ["blood-of-the-beast"]
section = ["Races", "Kitsune", "Alternate Racial Traits"]
tags = ["alternate", "kitsune"]
relations = [
  { kind = "part", target = "ref/race/kitsune", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-beast"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kitsune", replaces = ["kitsune-magic"] },
]
+++

Some talented kitsune take more naturally to shapeshifting than magic, and develop that gift. They
gain [Fox Shape](ref/feat/fox-shape) as a bonus feat at 1st level, ignoring its prerequisites. This
racial trait replaces kitsune magic.
