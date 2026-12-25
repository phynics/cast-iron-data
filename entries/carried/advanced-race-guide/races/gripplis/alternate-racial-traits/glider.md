+++
id = "ref/carried/advanced-race-guide/races/gripplis/alternate-racial-traits/glider"
kind = "racial_trait"
title = "Glider"
source_ids = ["advanced-race-guide"]
section = ["Races", "Gripplis", "Alternate Racial Traits"]
tags = ["alternate", "grippli"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Gripplis/Alternate Racial Traits/Glider", path = "advanced_race_guide/racial_trait/grippli/glider.json" },
]
relations = [
  { kind = "part", target = "ref/race/grippli", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "190"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/grippli", replaces = ["swamp-stride"] },
]
+++

Gripplis' aerodynamic bodies and thick webbing between the toes enable a falling grippli to treat
the distance fallen as half the actual distance. The grippli can steer himself while falling, moving
horizontally up to a number of feet equal to half the vertical distance fallen. The grippli cannot
use this trait if it is wearing heavy armor, is carrying a heavy load, or is unable to react to the
fall (such as being helpless). This racial trait replaces swamp stride.
