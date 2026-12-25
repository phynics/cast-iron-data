+++
id = "ref/spell/pick-your-poison"
kind = "spell"
title = "Pick Your Poison"
aon = "SpellDisplay.aspx?ItemName=Pick%20Your%20Poison"
source_ids = ["inner-sea-gods", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "pick_your_poison", path = "json/spells7.json" },
]
access = [
  { who = "ref/faith/cayden-cailean", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "238"
[[sources]]
publication = "gods-and-magic"
page = "11"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "10 minutes/level"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "A new poison only intoxicates until the spell ends. The poison takes effect afterward.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Bard, Cleric, Inquisitor, Oracle, Skald, Warpriest, Witch
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 10 minutes/level
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Subschool: healing
Descriptors: mind-affecting
:::

This spell temporarily converts even the deadliest poison affecting a creature into an intoxicating
alcohol. If the subject is affected by a poison effect while under the effects of this spell,
instead of the poison's normal effect, she feels intoxicated as if she'd just had a very strong
drink and takes a -2 penalty on attacks, saves, and checks for the duration of the spell. When the
spell's duration expires, the penalty ends and the poison's normal effects apply. Pick your poison
does not affect any poison effects that occurred before the spell was cast.

> _This spell is associated with [Cayden Cailean](ref/faith/cayden-cailean)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
