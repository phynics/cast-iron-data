+++
id = "ref/feat/mounted-onslaught"
kind = "feat"
title = "Mounted Onslaught"
aon = "FeatDisplay.aspx?ItemName=Mounted%20Onslaught"
source_ids = ["adventurers-guide", "cities-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mounted_onslaught", path = "json/feat11.json" },
]
access = [
  { who = "ref/rule/aff-deserts", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "15"
[[sources]]
publication = "cities-of-golarion"
page = "50"

[fields]
kind = "feat"
prerequisites = "Mounted Combat, Trample, Ride 5 ranks."
prerequisite_feats = ["ref/feat/mounted-combat", "ref/feat/trample"]
benefit = "On your turn, you can overrun more than one creature. Each overrun combat maneuver check beyond the first takes a cumulative -5 penalty. If you fail to overrun a target, your movement ends. Your mount can make only a single hoof attack against one target that is knocked prone by your overrun (not one per prone opponent)."
normal = "You can perform only one overrun combat maneuver per round."
+++

You and your mount can shatter an enemy's line with your unyielding assault.\
**Prerequisites:** [Mounted Combat](ref/feat/mounted-combat), [Trample](ref/feat/trample), Ride 5
ranks.\
**Benefit:** On your turn, you can [overrun](ref/rule/overrun) more than one creature. Each overrun
combat maneuver check beyond the first takes a cumulative -5 penalty. If you fail to overrun a
target, your movement ends. Your mount can make only a single hoof attack against one target that is
knocked prone by your overrun (not one per prone opponent).\
**Normal:** You can perform only one overrun combat maneuver per round.
