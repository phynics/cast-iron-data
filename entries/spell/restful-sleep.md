+++
id = "ref/spell/restful-sleep"
kind = "spell"
title = "Restful Sleep"
aon = "SpellDisplay.aspx?ItemName=Restful%20Sleep"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "restful_sleep", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "239"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Bard", level = 1 },
  { class = "Skald", level = 1 },
]
casting_time = "10 minutes"
components = "V, S, M (a pinch of sand)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature/level, no two of which can be more than 30 ft. apart" },
]
duration = "8 hours or 24 hours; see text"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Gain more hit points while sleeping.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Bard, Skald
Casting time: 10 minutes
Components: V, S, M (a pinch of sand)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 8 hours or 24 hours; see text
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: one creature/level, no two of which can be more than 30 ft. apart
:::

You cast this spell immediately prior to resting. While under the effects of this spell, you and
your allies enjoy a restful night's sleep. If a subject completes a full night's rest, it regains
hit points as if it had undergone a full day of [bed rest](ref/rule/healing) (regaining twice its
character level in hit points). If a subject completes a full day's rest, it regains three times its
character level in hit points. Any significant interruption during the rest (such as being awoken)
prevents any healing that night and ends the effect of this spell on the awakened subject. Any
healing acquired while under the effects of restful sleep is considered natural healing, and has no
affect on effects requiring magical healing to cure.
