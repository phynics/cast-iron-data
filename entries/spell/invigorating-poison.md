+++
id = "ref/spell/invigorating-poison"
kind = "spell"
title = "Invigorating Poison"
aon = "SpellDisplay.aspx?ItemName=Invigorating%20Poison"
source_ids = ["dirty-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "invigorating_poison", path = "json/spells14.json" },
]
[[sources]]
publication = "dirty-tactics-toolbox"
page = "28"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (an apple seed)"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 minutes/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Poison's ability damage becomes a +4 bonus instead. Works once, against one poison.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Cleric, Druid, Hunter, Investigator, Oracle, Shaman, Warpriest
Casting time: 1 standard action
Components: V, S, M/DF (an apple seed)
Range: touch
Duration: 10 minutes/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
:::

The body of the target creature gains a metabolic response that allows it to benefit from normally
deadly toxins. When a poison would cause ability damage to the target creature, the target instead
gains a +4 alchemical bonus to that ability score. The spell then immediately ends, but the bonus
lasts for a number of minutes equal to the amount of ability damage the poison would have caused. If
the poison would deal more than one type of ability damage, each bonus has a separate duration. If
the poison has effects other than ability damage (such as unconsciousness or ability drain), these
effects apply normally. This spell affects only a single poison; if multiple poisons affect the
target simultaneously, this spell prevents only ability damage and grants the appropriate bonuses
for the poison that would cause the most damage.
