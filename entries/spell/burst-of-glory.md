+++
id = "ref/spell/burst-of-glory"
kind = "spell"
title = "Burst of Glory"
aon = "SpellDisplay.aspx?ItemName=Burst%20of%20Glory"
source_ids = ["inner-sea-gods", "gods-and-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "burst_of_glory", path = "json/spells2.json" },
]
access = [
  { who = "ref/faith/iomedae", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "230"
[[sources]]
publication = "gods-and-magic"
page = "21"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Cleric", level = 5 },
  { class = "Inquisitor", level = 4 },
  { class = "Oracle", level = 5 },
  { class = "Paladin", level = 4 },
  { class = "Warpriest", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "10 ft."
effects = [
  { label = "Area", value = "10-ft.-radius burst, centered on you" },
]
duration = "1 round/level (d; see text)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Allies: +1 attack and fear saves; temp hp (max 20). 1 temporary hp per caster level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Inquisitor, Paladin\
5: Cleric, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: 10 ft.
Duration: 1 round/level (d; see text)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Area: 10-ft.-radius burst, centered on you
Subschool: compulsion
Descriptors: mind-affecting
:::

Allies in the area of this spell at the time of casting gain a +1 sacred bonus on attack rolls and
saves against fear effects, plus 1 temporary hit point per caster level (maximum 20). You shine with
a white or golden radiance equal to a torch for the spell's duration, though you can dismiss the
glow effect as a free action.

> _This spell is associated with [Iomedae](ref/faith/iomedae)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
