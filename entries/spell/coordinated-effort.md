+++
id = "ref/spell/coordinated-effort"
kind = "spell"
title = "Coordinated Effort"
aon = "SpellDisplay.aspx?ItemName=Coordinated%20Effort"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "coordinated_effort", path = "json/spells12.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "212"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Bard", level = 3 },
  { class = "Inquisitor", level = 3 },
  { class = "Psychic", level = 4 },
  { class = "Skald", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "you plus one willing creature per 3 levels, no two of which can be more than 30 ft. part" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Grants allies a teamwork feat.", publication = "advanced-players-guide", page = "196" }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Bard, Inquisitor, Skald\
4: Psychic
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Targets: you plus one willing creature per 3 levels, no two of which can be more than 30 ft. part
:::

Choose a single teamwork feat that you possess. You forge a link with your allies, allowing them to
gain the benefits of the chosen feat even if they do not have it themselves. You must be a part of
the group qualifying for a given bonus for your allies to gain the benefits. For example, two of
your allies flanking an orc would gain no benefit from your [Outflank](ref/feat/outflank) feat, but
an ally flanking the orc with you would. Your allies' positioning and actions must still meet the
prerequisites listed in the teamwork feat for either of you to receive the listed bonus.
