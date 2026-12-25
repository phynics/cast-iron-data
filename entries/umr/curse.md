+++
id = "ref/umr/curse"
kind = "rule"
title = "Curse"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "curse", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "291"
[[sources]]
publication = "bestiary-6"
page = "291"
[[sources]]
publication = "bestiary"
page = "299"
[[sources]]
publication = "bestiary-2"
page = "295"
[[sources]]
publication = "bestiary-3"
page = "293"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Inflicts a curse; a save, if any, is usually Will. Effects vary; remove curse ends it.", written = true }
+++

## Curse (Su)

The creature can inflict a curse upon its enemies. The effects, including its save, frequency, and
cure, are included in the creature's description. If a curse allows a saving throw, it is usually a
Will save (DC = 10 + 1/2 the cursing creature's racial HD + that creature's Charisma modifier; the
exact DC is given in the creature's descriptive text). Curses can be removed through
[remove curse](ref/spell/remove-curse) and similar effects.

**Format:** Curse Name (Su) Slam-contact; _save_ Will DC 14; _frequency_ 1/day; _effect_ 1d4 Str
drain

**Location:** Special Attacks and individual attacks

- [Affliction: Curse Name (Su)](ref/affliction/curse/curse-name-su)
