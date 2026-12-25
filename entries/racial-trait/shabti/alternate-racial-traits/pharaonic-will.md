+++
id = "ref/racial-trait/shabti/alternate-racial-traits/pharaonic-will"
kind = "racial_trait"
title = "Pharaonic Will"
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
  { race = "ref/race/shabti", replaces = ["spell-like-ability"] },
]
+++

Rather than working to influence others, some shabti focus inward. Once per day as an immediate
action after failing a save against a charm, compulsion, or fear effect, a shabti with this racial
trait can reroll the save with a +2 racial bonus.

This racial trait replaces spell-like ability.
