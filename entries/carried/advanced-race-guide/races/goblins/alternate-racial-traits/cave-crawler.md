+++
id = "ref/carried/advanced-race-guide/races/goblins/alternate-racial-traits/cave-crawler"
kind = "racial_trait"
title = "Cave Crawler"
source_ids = ["advanced-race-guide"]
section = ["Races", "Goblins", "Alternate Racial Traits"]
tags = ["alternate", "goblin"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Goblins/Alternate Racial Traits/Cave Crawler", path = "advanced_race_guide/racial_trait/goblin/cave_crawler.json" },
]
relations = [
  { kind = "part", target = "ref/race/goblin", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "114"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/goblin", replaces = ["normal-speed"], note = "The book prints \"fast movement\".", gives = { speeds = { land = 20, climb = 10 } } },
]
+++

Some goblins are born and raised in caves and rarely see the light of day. Goblins with this trait
gain a climb speed of 10 feet and the +8 racial bonus on Climb checks associated with having a climb
speed. Goblins with this racial trait have a base speed of 20 feet and lose the fast movement racial
trait.
