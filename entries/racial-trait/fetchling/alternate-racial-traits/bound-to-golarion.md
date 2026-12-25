+++
id = "ref/racial-trait/fetchling/alternate-racial-traits/bound-to-golarion"
kind = "racial_trait"
title = "Bound to Golarion"
source_ids = ["blood-of-shadows"]
section = ["Races", "Fetchlings", "Alternate Racial Traits"]
tags = ["alternate", "fetchling"]
relations = [
  { kind = "part", target = "ref/race/fetchling", label = "alternate" },
]
[[sources]]
publication = "blood-of-shadows"
page = "6"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/fetchling", changes = ["native-outsider", "skilled"], note = "Counts as humanoid (human) as well as outsider (native)." },
]
+++

Some Nidalese fetchlings are from families that have fearfully avoided the Shadow Plane, living on
Golarion for generations. As a result, these fetchlings are closely tied to the Material Plane.
Fetchlings with this racial trait count as outsiders with the native subtype and humanoids with the
human subtype for any effect related to race, including feat prerequisites and spells that affect
humanoids. They can pass for human without using the Disguise skill. This racial trait replaces the
+2 racial bonus on Knowledge (planes) checks from the skilled racial trait, and alters the native
outsider racial trait.
