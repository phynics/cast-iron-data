+++
id = "ref/spell/deadeyes-arrow"
kind = "spell"
title = "Deadeye's Arrow"
aon = "SpellDisplay.aspx?ItemName=Deadeye%27s%20Arrow"
source_ids = ["inner-sea-gods", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "deadeyes_arrow", path = "json/spells3.json" },
]
access = [
  { who = "ref/faith/erastil", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "232"
[[sources]]
publication = "gods-and-magic"
page = "15"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["electricity"]
levels = [
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (one arrow)"
range = "Medium (100 ft. + 10 ft./level) or see text"
effects = [
  { label = "Effect", value = "arrow of electricity" },
]
duration = "instantaneous or 1 round (see text)"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Electric arrow deals 1d6 +1/level (max +5). Or fire it upward as a loud beacon.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 1: Bloodrager, Druid, Hunter, Inquisitor, Magus, Paladin, Ranger\
2: Cleric, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, M (one arrow)
Range: Medium (100 ft. + 10 ft./level) or see text
Duration: instantaneous or 1 round (see text)
Saving throw: none
Spell resistance: yes
Effect: arrow of electricity
Descriptors: electricity
:::

You create an arrow made of crackling electricity, which you may use for one of two effects.

_Attack:_ You may throw the arrow up to Medium range or fire it from a bow up to the bow's maximum
range. Either use is a ranged touch attack. The arrow deals 1d6 points of electricity damage + 1
point per level (maximum +5).

_Beacon:_ You throw or fire the arrow straight up. When it reaches maximum range or a solid surface
(such as the roof of a cave) it explodes in a peal of thunder and forms a forked bolt of electricity
resembling Erastil's holy symbol, which lingers for 1 round. The thunder and lightning are as loud
and bright as natural thunder and lightning, but they do not harm any nearby creatures.

> _This spell is associated with [Erastil](ref/faith/erastil)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
