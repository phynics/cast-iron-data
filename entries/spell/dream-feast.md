+++
id = "ref/spell/dream-feast"
kind = "spell"
title = "Dream Feast"
aon = "SpellDisplay.aspx?ItemName=Dream%20Feast"
source_ids = ["inner-sea-gods", "pathfinder-2-the-skinsaw-murders"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "dream_feast", path = "json/spells13.json" },
]
access = [
  { who = "ref/faith/desna", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "232"
[[sources]]
publication = "pathfinder-2-the-skinsaw-murders"
page = "72"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target's next sleep feeds them like a good meal. It takes at least 1 hour of sleep.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Cleric, Druid, Hunter, Oracle, Ranger, Shaman, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Subschool: creation
:::

The next time the target sleeps (within the next 8 hours), she dreams of a rich feast with her
favorite foods and drinks. When she awakens, she is sated as if she had eaten a nutritious meal,
regardless of what she dreamed she ate. The target must sleep for at least 1 hour to gain the
benefits of this spell. Being awakened during this period interrupts the spell and cancels its
effects.

If you sleep with this spell prepared, you may automatically expend it while you sleep to gain the
spell's benefit. This expenditure does not count as spellcasting for the purpose of determining
available spell slots (you could go to sleep at midnight, expend this spell during an 8-hour period
of sleep, and still prepare your full allotment of spells in the morning).

> _This spell is associated with [Desna](ref/faith/desna)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
