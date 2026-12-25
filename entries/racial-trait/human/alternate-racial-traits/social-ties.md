+++
id = "ref/racial-trait/human/alternate-racial-traits/social-ties"
kind = "racial_trait"
title = "Social Ties"
source_ids = ["inner-sea-races"]
section = ["Races", "Humans", "Alternate Racial Traits"]
tags = ["alternate", "human"]
relations = [
  { kind = "part", target = "ref/race/human", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "214"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/human", replaces = ["skilled"] },
]
+++

Some human societies run on complex webs of favors and loyalties that canny members can intuitively
exploit with relative ease. These humans gain a +2 racial bonus on Diplomacy checks, and on any
skill checks to recruit members and teams for an organization. They also add a +1 racial bonus to
their Leadership scores (if they gain the [Leadership](ref/feat/leadership) feat). This racial trait
replaces skilled.
