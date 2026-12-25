+++
id = "ref/spell/rovagugs-fury"
kind = "spell"
title = "Rovagug's Fury"
aon = "SpellDisplay.aspx?ItemName=Rovagug%27s%20Fury"
source_ids = ["inner-sea-gods", "pathfinder-23-the-impossible-eye", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rovagugs_fury", path = "json/spells8.json" },
]
access = [
  { who = "ref/faith/rovagug", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "239"
[[sources]]
publication = "pathfinder-23-the-impossible-eye"
page = "66"
[[sources]]
publication = "gods-and-magic"
page = "33"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Adept", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "30 ft."
effects = [
  { label = "Area", value = "cone-shaped burst" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "One check trips all on the ground in a 30-ft. cone. Any size of creature can be tripped.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Adept, Arcanist, Bloodrager, Cleric, Inquisitor, Oracle, Red Mantis Assassin, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: 30 ft.
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Area: cone-shaped burst
:::

You create a minor earthquake that can trip creatures. Attempt a single combat maneuver check and
apply the result against the CMD of every creature in the area. If your roll equals or exceeds a
creature's CMD, that creature is knocked prone. This trip attack does not provoke an attack of
opportunity (though you do provoke one for casting the spell), nor are you knocked prone if you fail
the check by 10 or more. Unlike with a regular trip attack, you can trip any creature touching the
ground, regardless of size. [Improved Trip](ref/feat/improved-trip) does not affect this spell in
any way. Though the earthquake is small and focused on the ground, if the area is particularly
unstable, the spell might cause items to topple, stones to shake loose from the walls or ceiling,
and so on at the GM's discretion.

> _This spell is associated with [Rovagug](ref/faith/rovagug)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
