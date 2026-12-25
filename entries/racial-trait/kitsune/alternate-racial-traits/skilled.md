+++
id = "ref/racial-trait/kitsune/alternate-racial-traits/skilled"
kind = "racial_trait"
title = "Skilled"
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
  { race = "ref/race/kitsune", replaces = ["agile", "kitsune-magic"] },
]
+++

Some kitsune focus on diversifying their skill set in order to better blend in with their human
peers. They gain an additional skill rank at 1st level and one additional skill rank whenever they
gain a level. This racial trait replaces agile and kitsune magic.
