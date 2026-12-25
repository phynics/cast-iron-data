+++
id = "ref/feat/mounted-blade"
kind = "feat"
title = "Mounted Blade"
aon = "FeatDisplay.aspx?ItemName=Mounted%20Blade"
source_ids = ["adventurers-guide", "qadira-gateway-to-the-east", "qadira-jewel-of-the-east"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mounted_blade", path = "json/feat11.json" },
]
access = [
  { who = "ref/rule/aff-deserts", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "15"
[[sources]]
publication = "qadira-gateway-to-the-east"
page = "9"
[[sources]]
publication = "qadira-jewel-of-the-east"
page = "15"

[fields]
kind = "feat"
prerequisites = "Mounted Combat, Ride-By Attack, Ride 3 ranks."
prerequisite_feats = ["ref/feat/mounted-combat", "ref/feat/ride-by-attack"]
benefit = "When you use the Ride-By Attack feat, if your attack hits, you can also make an attack against a target adjacent to your original target. You take a -5 penalty on this additional attack, which does not benefit from any effects of a charge."
+++

You can use the momentum of your mount to carry your weapon through one foe and into another.\
**Prerequisites:** [Mounted Combat](ref/feat/mounted-combat),
[Ride-By Attack](ref/feat/ride-by-attack), Ride 3 ranks.\
**Benefit:** When you use the [Ride-By Attack](ref/feat/ride-by-attack) feat, if your attack hits,
you can also make an attack against a target adjacent to your original target. You take a -5 penalty
on this additional attack, which does not benefit from any effects of a charge.
