+++
id = "ref/spell/probe-history"
kind = "spell"
title = "Probe History"
aon = "SpellDisplay.aspx?ItemName=Probe%20History"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "probe_history", path = "json/spells14.json" },
]
access = [
  { who = "ref/race/half-elf", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "222"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 3 },
  { class = "Occultist", level = 3 },
  { class = "Oracle", level = 4 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Warpriest", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 round"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Recall a topic via a target's alternate history. +5 on the Knowledge check.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Medium\
3: Bard, Mesmerist, Occultist, Skald\
4: Arcanist, Cleric, Inquisitor, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 round
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates
Spell resistance: yes
Targets: one creature
:::

> _The following spell is available to the indicated race or ethnicity:
> [Half-Elf](ref/race/half-elf)_

You gain a glimpse of a potential reality similar to this one but that never was. If the target
fails her Will save, you can ask about one topic and attempt the appropriate Knowledge check with a
+5 competence bonus; track Knowledge checks attempted with this spell separately for the purpose of
disallowing retries on Knowledge checks. You learn information on that topic from a reality in which
you were an acquaintance of the target, although the differences in that reality might cause the
answer to be subtly different than in your own. Once you have probed a target's history,
successfully or not, you cannot target the same creature's history or search for the same
information in another creature's history.
