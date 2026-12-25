+++
id = "ref/racial-trait/kitsune/alternate-racial-traits/multilingual"
kind = "racial_trait"
title = "Multilingual"
source_ids = ["blood-of-the-beast"]
section = ["Races", "Kitsune", "Alternate Racial Traits"]
tags = ["alternate", "kitsune"]
relations = [
  { kind = "part", target = "ref/race/kitsune", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-beast"
page = "12"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/kitsune", replaces = ["agile", "languages"] },
]
gives = { languages = ["Common", "Senzar", "the racial language of their human form's ethnicity"], bonus_languages_any = true }
+++

Although most kitsune speak only Common, some quickly learn other human languages in order to give
themselves an edge when dealing with humanity. They speak Common, Senzar, and the racial language of
their human form's ethnicity, and they can learn any language they want (except Druidic and other
secret languages) if they have high Intelligence scores. This racial trait replaces agile as well as
a kitsune's normal languages.
