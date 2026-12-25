+++
id = "ref/racial-trait/gillman/alternate-racial-traits/venomkissed"
kind = "racial_trait"
title = "Venomkissed"
source_ids = ["blood-of-the-sea"]
section = ["Races", "Gillmen", "Alternate Racial Traits"]
tags = ["alternate", "gillman"]
relations = [
  { kind = "part", target = "ref/race/gillman", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-sea"
page = "9"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/gillman", replaces = ["enchantment-resistance"] },
]
+++

Some gillmen display an innate resistance to the toxic creatures of the deep. In gillman
communities, venomkissed gillmen take on the dangerous task of domesticating jellyfish, octopuses,
sea snakes, and other venomous creatures. Solitary venomkissed gillmen make their homes near beds of
poisonous coral and anemones, using the creatures as natural defense. Gillmen with this racial trait
gain a +2 racial saving throw bonus against poison. This racial trait replaces enchantment
resistance.
