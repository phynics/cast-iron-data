+++
id = "ref/spell/sealed-sending"
kind = "spell"
title = "Sealed Sending"
aon = "SpellDisplay.aspx?ItemName=Sealed%20Sending"
source_ids = ["inner-sea-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sealed_sending", path = "json/spells15.json" },
]
[[sources]]
publication = "inner-sea-intrigue"
page = "61"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
descriptors = ["language-dependent"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "unlimited"
effects = [
  { label = "Effect", value = "one nonmagical parchment with a written message" },
]
duration = "1 hour/level or until discharged"
saving_throw = "none (harmless)"
spell_resistance = "no (harmless)"
summary = { text = "Send a 50-word note to any place you have seen. Lower-level spells cannot trace it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 5: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: unlimited
Duration: 1 hour/level or until discharged
Saving throw: none (harmless)
Spell resistance: no (harmless)
Effect: one nonmagical parchment with a written message
Subschool: creation
Descriptors: language-dependent
:::

You create a scroll bearing a message in any language you can speak, with a maximum length of 50
words. The scroll magically appears anywhere you have viewed at least once on the same plane of
existence you are on now. When the spell ends or when the message has been read completely, the
scroll disintegrates, leaving no trace. This spell cannot be detected, traced, or blocked by any
spell of a lower level.
