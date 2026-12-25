+++
id = "ref/feat/small-but-deadly"
kind = "feat"
title = "Small But Deadly"
aon = "FeatDisplay.aspx?ItemName=Small%20But%20Deadly"
source_ids = ["kobolds-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "small_but_deadly", path = "json/feat14.json" },
]
relations = [
  { kind = "prerequisite", target = "ref/feat/weapon-focus", label = "or" },
]
access = [
  { who = "ref/race/kobold", strength = "common" },
]
[[sources]]
publication = "kobolds-of-golarion"
page = "25"

[fields]
kind = "feat"
prerequisites = "Weapon Focus or natural weapon, Small size or smaller."
prerequisite_feats = ["ref/feat/weapon-focus"]
benefit = "You ignore your Strength penalty to damage when making attacks with your racial natural weapons and weapons for which you have the Weapon Focus feat."
+++

You have learned to make the most of certain weapons, despite your physical weakness.\
**Prerequisites:** [Weapon Focus](ref/feat/weapon-focus) or natural weapon, Small size or smaller.\
**Benefit:** You ignore your Strength penalty to damage when making attacks with your racial natural
weapons and weapons for which you have the Weapon Focus feat.
