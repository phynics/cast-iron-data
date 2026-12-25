+++
id = "ref/carried/advanced-race-guide/races/oreads/alternate-racial-traits/crystalline-form"
kind = "racial_trait"
title = "Crystalline Form"
source_ids = ["advanced-race-guide"]
section = ["Races", "Oreads", "Alternate Racial Traits"]
tags = ["alternate", "oread"]
provenance = [
  { dataset = "psrd-data", record = "pfsrd://Advanced Race Guide/Races/Oreads/Alternate Racial Traits/Crystalline Form", path = "advanced_race_guide/racial_trait/oread/crystalline_form.json" },
]
relations = [
  { kind = "part", target = "ref/race/oread", label = "alternate" },
]
[[sources]]
publication = "advanced-race-guide"
page = "144"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/oread", replaces = ["earth-affinity"] },
]
+++

Oreads with this trait gain a +2 racial bonus to AC against rays thanks to their reflective
crystalline skin. In addition, once per day, they can deflect a single ray attack targeted at them
as if they were using the Deflect Arrows feat. This racial trait replaces earth affinity.
