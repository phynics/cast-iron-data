+++
id = "ref/spell/beacon-of-luck"
kind = "spell"
title = "Beacon of Luck"
aon = "SpellDisplay.aspx?ItemName=Beacon%20of%20Luck"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "beacon_of_luck", path = "json/spells12.json" },
]
access = [
  { who = "ref/faith/desna", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "229"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Inquisitor", level = 4 },
  { class = "Oracle", level = 3 },
  { class = "Paladin", level = 4 },
  { class = "Skald", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a tuft of rabbit fur)"
range = "personal; see text"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "+2 on your saves; allies can roll one save twice. Each ally can benefit once a day.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Bard, Cleric, Oracle, Skald, Warpriest\
4: Inquisitor, Paladin
Casting time: 1 standard action
Components: V, S, M/DF (a tuft of rabbit fur)
Range: personal; see text
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
:::

You send out a burst of luck with a 30-foot radius centered around you. While the beacon of luck is
in effect, you gain a +2 sacred bonus on all saving throws. As an immediate action before a saving
throw is made, allies within the area can choose to benefit from this luck, rolling twice for a
saving throw and taking the better result. Once a creature benefits from the beacon of luck in this
way, it cannot gain the benefit of this spell for 24 hours.

> _This spell is associated with [Desna](ref/faith/desna)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
