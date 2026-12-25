+++
id = "ref/spell/lightfingers"
kind = "spell"
title = "Lightfingers"
aon = "SpellDisplay.aspx?ItemName=Lightfingers"
source_ids = ["blood-of-the-beast"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "lightfingers", path = "json/spells6.json" },
]
access = [
  { who = "ref/race/tengu", strength = "common" },
]
[[sources]]
publication = "blood-of-the-beast"
page = "27"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Psychic", level = 1 },
  { class = "Spiritualist", level = 1 },
  { class = "Witch", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Make a foe drop an item, or disarm or steal afar. Item: nonmagical, up to 1 lb./level.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Psychic, Spiritualist, Witch
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Target: one creature
:::

> _While [tengus](ref/race/tengu) are renowned for their supposed ability to eat bad luck or hex
> with a foul stare, most tengus have long forgotten the jinx magic their ancestors perfected
> millennia ago in the mountains of Tian Xia to confound meddling visitors bearing imperial decrees.
> Only a handful of these luck-manipulating spells now remain known outside the secretive temples of
> Hei Feng, largely practiced by tengu witches and the occasional tengu or halfling rogue, by way of
> the [major magic](ref/talent/major-magic) rogue talent._

A flutter of subtle, telekinetic force causes your target to drop a single nonmagical carried item
weighing no more than 1 pound per caster level, such as a coin purse, a key ring, or a loose object
in its pocket. The target must succeed at a Perception check against the spell's save DC to notice
the dropped item. You select what item the target drops as long as you can see both your target and
the item you wish to affect. This use of the spell can't cause a target to lose a held item or
anything it is wearing, including jewelry.

You can instead cast lightfingers to attempt a single disarm or steal combat maneuver, using your
caster level instead of your base attack bonus, and using your Charisma, Intelligence, or Wisdom
modifier, whichever is highest, instead of your Strength modifier. This disarm or steal attempt does
not provoke attacks of opportunity and cannot be affected by feats or other means of altering a
combat maneuver's effects. This use of the spell is immediately obvious.
