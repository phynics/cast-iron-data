+++
id = "ref/racial-trait/human/alternate-racial-traits/piety"
kind = "racial_trait"
title = "Piety"
source_ids = ["horror-adventures"]
section = ["Races", "Humans", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "horror-adventures"
page = "41"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["bonus-feat"] },
]
+++

Humans place great trust in the gods to protect them. Humans with this trait receive a +2 racial
bonus on Knowledge (religion) checks and Knowledge (religion) is always a class skill for them. In
addition, once per day before attempting an attack roll, saving throw, ability check, or skill
check, such a human can call out to his deity in order to receive a +2 racial bonus on that roll; he
can use this ability only if he is able to speak. This racial trait replaces the bonus feat racial
trait.
