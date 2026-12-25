+++
id = "ref/racial-trait/fetchling/alternate-racial-traits/shadow-agent"
kind = "racial_trait"
title = "Shadow Agent"
source_ids = ["inner-sea-races"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", replaces = ["skilled"] },
]
+++

Families of fetchlings in Shadow Absalom and Nidal make their livings serving as agents, diplomats,
and spies mediating between humans and the powers of the Plane of Shadow. They gain a +2 racial
bonus on Bluff and Diplomacy checks. This racial trait replaces skilled.
