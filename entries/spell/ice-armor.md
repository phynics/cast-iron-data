+++
id = "ref/spell/ice-armor"
kind = "spell"
title = "Ice Armor"
aon = "SpellDisplay.aspx?ItemName=Ice%20Armor"
source_ids = ["inner-sea-gods", "pathfinder-38-racing-to-ruin"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ice_armor", path = "json/spells5.json" },
]
access = [
  { who = "ref/faith/gozreh", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "236"
[[sources]]
publication = "pathfinder-38-racing-to-ruin"
page = "71"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["cold", "water"]
levels = [
  { class = "Bloodrager", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 minute"
components = "V, S, F (5 gallons of water)"
range = "0 ft.; see text"
effects = [
  { label = "Effect", value = "a suit of armor made of ice" },
]
duration = "1 hour/level or until destroyed"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Ice armor protects like a breastplate, with 30 hp. Fire damage wears its bonus down.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Bloodrager, Cleric, Druid, Hunter, Oracle, Warpriest
Casting time: 1 minute
Components: V, S, F (5 gallons of water)
Range: 0 ft.; see text
Duration: 1 hour/level or until destroyed
Saving throw: none
Spell resistance: no
Effect: a suit of armor made of ice
Descriptors: cold, water
:::

You create a suit of armor made of ice. While cold to the touch, it does not harm the wearer,
especially if worn over normal clothing (though it can hasten the effects of exposure in cold
environments). It offers the same protection as a breastplate, except it has
[hardness](ref/rule/breaking-things#sec-smashing-an-object) 0 and 30 hit points. If the intended
wearer is immersed in water when you cast this spell, you may form the armor around the wearer (who
may be you); otherwise the wearer must don the armor normally. Attacks against the wearer that
create heat or fire degrade the armor, reducing its armor bonus by 1 for every 5 points of fire
damage the wearer takes; when the armor's bonus to AC reaches 0, the armor is destroyed and the
spell ends. Because the ice is slightly buoyant, the wearer gains a +2 circumstance bonus on Swim
checks, except when swimming downward. Druids can wear ice armor without penalty.

> _This spell is associated with [Gozreh](ref/faith/gozreh)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
