+++
id = "ref/spell/preserve"
kind = "spell"
title = "Preserve"
aon = "SpellDisplay.aspx?ItemName=Preserve"
source_ids = ["inner-sea-temples"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "preserve", path = "json/spells14.json" },
]
access = [
  { who = "ref/faith/pharasma", strength = "common" },
]
[[sources]]
publication = "inner-sea-temples"
page = "43"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Adept", level = 1 },
  { class = "Arcanist", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Medium", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Ranger", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Spiritualist", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a pinch of salt)"
range = "touch"
effects = [
  { label = "Target", value = "one or more objects touched, up to 1 lb./level" },
]
duration = "1 week"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Keep food and perishables fresh for one week. Works on small bodies too.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 1: Adept, Arcanist, Cleric, Hunter, Medium, Occultist, Oracle, Ranger, Shaman, Sorcerer, Spiritualist, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a pinch of salt)
Range: touch
Duration: 1 week
Saving throw: Will negates (object)
Spell resistance: yes (object)
Target: one or more objects touched, up to 1 lb./level
:::

You imbue one or more objects with magic that dramatically slows down natural processes that lead to
decay and spoilage. For the duration of the spell, food, water, plants, and other perishable objects
affected by the spell remain as fresh as they were when the spell was cast. The spell also protects
these objects against spells of the same level or lower that cause spoilage, such as
[putrefy food and drink](ref/spell/putrefy-food-and-drink). When the duration of preserve expires,
the objects resume aging at their normal rate. The spell also works on severed body parts and the
bodies of small creatures as per [gentle repose](ref/spell/gentle-repose), provided that the weight
of the creature or part does not exceed the spell's limit.

Preserve can be made permanent with a [permanency](ref/spell/permanency) spell by a caster of 9th
level or higher for 500 gp.
