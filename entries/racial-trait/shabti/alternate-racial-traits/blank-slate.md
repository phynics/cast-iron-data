+++
id = "ref/racial-trait/shabti/alternate-racial-traits/blank-slate"
kind = "racial_trait"
title = "Blank Slate"
source_ids = ["plane-hoppers-handbook"]
section = ["Races", "Shabti", "Alternate Racial Traits"]
tags = ["alternate", "shabti"]
relations = [
  { kind = "part", target = "ref/race/shabti", label = "alternate" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "23"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/shabti", replaces = ["past-life-knowledge"] },
]
+++

Some shabti are bereft of memories of their past lives but can accomplish great improvisations.
Shabti with this racial trait can, once per day as a free action, treat any skill as though they had
a number of ranks equal to half of their character levels for one skill check (minimum 1 rank).

This racial trait replaces past life knowledge.
