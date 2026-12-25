+++
id = "ref/racial-trait/geniekin/alternate-racial-traits/mostly-human"
kind = "racial_trait"
title = "Mostly Human"
source_ids = ["inner-sea-races"]
section = ["Races", "Geniekin", "Alternate Racial Traits"]
tags = ["alternate", "ifrit", "oread", "suli", "sylph", "undine"]
relations = [
  { kind = "part", target = "ref/race/ifrit", label = "alternate" },
  { kind = "part", target = "ref/race/oread", label = "alternate" },
  { kind = "part", target = "ref/race/suli", label = "alternate" },
  { kind = "part", target = "ref/race/sylph", label = "alternate" },
  { kind = "part", target = "ref/race/undine", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/ifrit", changes = ["native-outsider", "languages"], note = "Counts as humanoid (human) as well as outsider (native).", gives = { languages = ["Common"], bonus_languages = ["Aquan", "Auran", "Dwarven", "Elven", "Gnome", "Halfling", "Ignan", "Terran"] } },
  { race = "ref/race/oread", changes = ["native-outsider", "languages"], note = "Counts as humanoid (human) as well as outsider (native).", gives = { languages = ["Common"], bonus_languages = ["Aquan", "Auran", "Dwarven", "Elven", "Gnome", "Halfling", "Ignan", "Terran", "Undercommon"] } },
  { race = "ref/race/suli", changes = ["native-outsider", "languages"], note = "Counts as humanoid (human) as well as outsider (native).", gives = { languages = ["Common"] } },
  { race = "ref/race/sylph", changes = ["native-outsider", "languages"], note = "Counts as humanoid (human) as well as outsider (native).", gives = { languages = ["Common"], bonus_languages = ["Aquan", "Auran", "Dwarven", "Elven", "Gnome", "Halfling", "Ignan", "Terran"] } },
  { race = "ref/race/undine", changes = ["native-outsider", "languages"], note = "Counts as humanoid (human) as well as outsider (native).", gives = { languages = ["Common"], bonus_languages = ["Aquan", "Auran", "Dwarven", "Elven", "Gnome", "Halfling", "Ignan", "Terran"] } },
]
+++

A few ifrits, oreads, sulis, sylphs, and undines have appearances much closer to those of their
human ancestors; in fact, they may not even realize their true race. Such geniekin appear to be
human, save perhaps minor features like unusual eye color, and they count as humanoid (human) as
well as outsider (native) for all purposes (such as humanoid-affecting spells such as
_[charm person](ref/spell/charm-person)_ or _[enlarge person](ref/spell/enlarge-person)_). These
geniekin do not automatically gain their associated elemental language (but may select it as a bonus
language if their Intelligence is high enough). This ability alters the geniekin's type, subtype,
and languages.
