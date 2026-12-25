+++
id = "ref/feat/sinister-reputation"
kind = "feat"
title = "Sinister Reputation"
aon = "FeatDisplay.aspx?ItemName=Sinister%20Reputation"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sinister_reputation", path = "json/feat14.json" },
]
relations = [
  { kind = "prerequisite", target = "ref/feat/persuasive", label = "or" },
]
access = [
  { who = "ref/rule/aff-profiteers", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "35"

[fields]
kind = "feat"
prerequisites = "Cha 13; Intimidate 5 ranks; Persuasive or renown social talent."
prerequisite_feats = ["ref/feat/persuasive"]
benefit = "By spending 8 hours cultivating your local legend in a settlement and then succeeding at an Intimidate check, your fearsome reputation becomes common knowledge. The DC is based on the [size of the settlement](ref/rule/the-shape-of-civilization) (see the Sinister Reputation table below). If the check succeeds, you can attempt an Intimidate check to demoralize a creature that has fewer Hit Dice than you as a swift action, and using Intimidate to force a creature to act friendly to you takes only half as long. You gain these benefits only while within the settlement and while not disguised. These benefits last for a number of days equal to your half your level + your Charisma modifier."
special = "This feat's benefits always apply to a vigilante's area of renown, and he can choose whether the reputation and benefits apply to his social identity, vigilante identity, or both. You can always apply this feat's benefits to followers and cohorts gained from Leadership or similar abilities."
+++

You need spook only a few souls to scare a whole city.\
**Prerequisites:** Cha 13; Intimidate 5 ranks; [Persuasive](ref/feat/persuasive) or renown social
talent.\
**Benefit:** By spending 8 hours cultivating your local legend in a settlement and then succeeding
at an Intimidate check, your fearsome reputation becomes common knowledge. The DC is based on the
[size of the settlement](ref/rule/the-shape-of-civilization) (see the Sinister Reputation table
below). If the check succeeds, you can attempt an [Intimidate](ref/skill/intimidate) check to
demoralize a creature that has fewer Hit Dice than you as a swift action, and using Intimidate to
force a creature to act friendly to you takes only half as long. You gain these benefits only while
within the settlement and while not disguised. These benefits last for a number of days equal to
your half your level + your Charisma modifier.\
**Special:** This feat's benefits always apply to a [vigilante's](ref/class/vigilante) area of
renown, and he can choose whether the reputation and benefits apply to his social identity,
vigilante identity, or both. You can always apply this feat's benefits to followers and cohorts
gained from [Leadership](ref/feat/leadership) or similar abilities.

### Sinister Reputation Table

|Settlement Size|DC|
| --- | --- |
|Thorp|10|
|Hamlet|12|
|Village|15|
|Small town|18|
|Large town|20|
|Small city|25|
|Large city|30|
|Metropolis|35|
