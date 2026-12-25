+++
id = "ref/umr/disease"
kind = "rule"
title = "Disease"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "disease", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "292"
[[sources]]
publication = "bestiary-6"
page = "292"
[[sources]]
publication = "bestiary"
page = "299"
[[sources]]
publication = "bestiary-2"
page = "296"
[[sources]]
publication = "bestiary-3"
page = "294"
[[sources]]
publication = "bestiary-4"
page = "292"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Infects on contact or attack; usually Fort negates. DC, onset, and effect vary by disease.", written = true }
+++

## Disease (Ex or Su)

A creature with this ability causes disease in those it contacts. The effects of the disease,
including its save, frequency, and cure, are included in the creature's description. The saving
throw to negate the disease is usually a Fortitude save (DC = 10 + 1/2 infecting creature's racial
HD + that creature's Constitution modifier; the exact DC is given in the creature's descriptive
text). Diseases can be removed through [remove disease](ref/spell/remove-disease) and similar
effects.

**Format:** Disease Name (Ex or Su) Bite-injury; _save_ Fort DC 15, onset 1d3 days; _frequency_
1/day; _effect_ 1 Con damage; _cure_ 2 consecutive saves

**Location:** Special Attacks and individual attacks

- [Affliction: Disease Name (Ex or Su)](ref/affliction/disease/disease-name-ex-or-su)
