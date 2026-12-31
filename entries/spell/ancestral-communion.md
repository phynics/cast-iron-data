+++
id = "ref/spell/ancestral-communion"
kind = "spell"
title = "Ancestral Communion"
aon = "SpellDisplay.aspx?ItemName=Ancestral%20Communion"
source_ids = ["dwarves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ancestral_communion", path = "json/spells.json" },
]
access = [
  { who = "ref/race/dwarf", strength = "typical" },
]
[[sources]]
publication = "dwarves-of-golarion"
page = "24"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 minute"
components = "V, S, F/DF (stone or metal image of your ancestor)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Consult ancestors: +4 to +8 on Knowledge checks. Can also retry a failed check.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Bard, Cleric, Oracle, Skald, Warpriest
Casting time: 1 minute
Components: V, S, F/DF (stone or metal image of your ancestor)
Range: personal
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Target: you
:::

You contact the spirits of your ancestors and use their great wisdom to bolster your own knowledge.
Consulting with the spirits is a full-round action. If you consult with the spirits before making a
Knowledge check, you gain a +4 insight bonus on the check. If you have already failed at a Knowledge
check, you may consult with your ancestors and make another attempt. The insight bonus on these
checks increases to +6 at caster level 7th and +8 at caster level 11th. You may consult with the
spirits for this purpose as often as you like while the spell remains in effect. Only you can hear
the spirits speak to you.

Normally, only dwarves may learn or prepare this spell, though spellcasters of other races with
strong ties to their ancestors, or special individuals who greatly honor dwarven ancestors, may
sometimes be granted the ability to call upon these magics.
