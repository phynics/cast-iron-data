+++
id = "ref/spell/kreightons-perusal"
kind = "spell"
title = "Kreighton's Perusal"
aon = "SpellDisplay.aspx?ItemName=Kreighton%27s%20Perusal"
source_ids = ["pathfinder-society-primer"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "kreightons_perusal", path = "json/spells6.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-primer"
page = "10"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Magus", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "book touched" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless) (object)"
spell_resistance = "yes (harmless) (object)"
summary = { text = "Learn a book's contents as if skimmed for an hour. Gain any 1-hour reading bonus too.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Arcanist, Bard, Cleric, Magus, Oracle, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: Will negates (harmless) (object)
Spell resistance: yes (harmless) (object)
Target: book touched
:::

You gain a brief but incomplete understanding of one book's contents, equivalent to having skimmed
its pages for 1 hour. This insight is not sufficient to translate unknown languages, decipher codes,
or memorize text, but it does allow the caster to learn what topics the book discusses-invaluable to
a Pathfinder who must make a snap decision when performing research or deciding whether or not to
abscond with a volume. In addition, you instantly benefit from any bonuses or effects the book would
normally grant to anyone who reads it for 1 hour (such as the bonuses gained from reading volumes of
the [Pathfinder Chronicles](ref/eq-misc/pathfinder-chronicle)).
