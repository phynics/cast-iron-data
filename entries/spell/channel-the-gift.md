+++
id = "ref/spell/channel-the-gift"
kind = "spell"
title = "Channel the Gift"
aon = "SpellDisplay.aspx?ItemName=Channel%20the%20Gift"
source_ids = ["inner-sea-gods", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "channel_the_gift", path = "json/spells2.json" },
]
access = [
  { who = "ref/faith/nethys", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "230"
[[sources]]
publication = "gods-and-magic"
page = "27"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Ranger", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "ally spellcaster touched" },
]
duration = "1 round or see text"
saving_throw = "Will negates (harmless) or none"
spell_resistance = "yes (harmless) or no"
summary = { text = "Ally's next spell (3rd or lower) costs no slot. Ally must start it before your next turn.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Arcanist, Bard, Cleric, Druid, Hunter, Oracle, Ranger, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 1 round or see text
Saving throw: Will negates (harmless) or none
Spell resistance: yes (harmless) or no
Target: ally spellcaster touched
:::

You channel your magical power to fuel the target's spellcasting. The next spell the target casts of
3rd level or lower does not expend a spell slot; in effect, you are using your spell slot to power
the target's spell. The target must start casting this spell before your next turn, and the spell
cannot have a casting time longer than 1 full round. Your alignment, prohibited wizard school, and
other restrictions on your own spellcasting do not affect the target, nor do you suffer any backlash
from the target's choice of spell.

If you target yourself with this spell, you may spontaneously cast any prepared spell of 3rd level
or lower without expending its spell slot on your next turn (this aspect of the spell has no effect
if you are a spontaneous caster). The spell that's cast after channel the gift cannot have a casting
time longer than 1 full round.

> _This spell is associated with [Nethys](ref/faith/nethys)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
