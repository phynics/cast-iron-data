+++
id = "ref/umr/stench"
kind = "rule"
title = "Stench"
source_ids = ["bestiary-5", "bestiary-6", "bestiary", "bestiary-2", "bestiary-3", "bestiary-4"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "stench", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "300"
[[sources]]
publication = "bestiary-6"
page = "299"
[[sources]]
publication = "bestiary"
page = "304"
[[sources]]
publication = "bestiary-2"
page = "302"
[[sources]]
publication = "bestiary-3"
page = "300"
[[sources]]
publication = "bestiary-4"
page = "300"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Living creatures within 30 feet: Fort or be sickened. A save grants 24 hours of immunity.", written = true }
+++

## Stench (Ex)

A creature with the stench special ability secretes an oily chemical that other creatures find
offensive. All living creatures (except those with the stench special ability) within 30 feet must
succeed at a Fortitude save or be sickened (DC = 10 + 1/2 the racial HD of the creature with
stench + that creature's Constitution modifier; the exact DC is given in the creature's descriptive
text). The duration of the sickened condition is given in the creature's descriptive text. Creatures
that successfully save cannot be affected by the same creature's stench for 24 hours. A
[delay poison](ref/spell/delay-poison) or [neutralize poison](ref/spell/neutralize-poison) spell
removes the effect from the sickened creature. Creatures with immunity to poison are unaffected, and
creatures resistant to poison receive their normal bonus on their saving throws.

**Format:** stench (DC 15, 10 rounds)

**Location:** Aura
