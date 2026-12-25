+++
id = "ref/spell/rune-trace"
kind = "spell"
title = "Rune Trace"
aon = "SpellDisplay.aspx?ItemName=Rune%20Trace"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rune_trace", path = "json/spells8.json" },
]
access = [
  { who = "ref/rule/aff-i-tradition", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "60"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 minute"
components = "V, S, M (pinch of powdered gemstones worth 25 gp)"
range = "touch"
effects = [
  { label = "Target", value = "rune touched" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Learn a rune's age, language and purpose by touch. +5 to disable or dispel it if magical.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 1: Arcanist, Bard, Cleric, Occultist, Oracle, Psychic, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 minute
Components: V, S, M (pinch of powdered gemstones worth 25 gp)
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: rune touched
:::

By immersing yourself fully in the intricacies of a carved or written rune of any kind, you can
divine the elements of that rune's nature. While casting rune trace, you must run your fingers
(which cannot be gloved at the time) over the rune, glyph, symbol, or other marking you want to
examine (hereafter referred to as the "rune"). This does not trigger any effects that touching the
rune would normally trigger. Runes, symbols, and other effects that trigger when read still trigger
as normal if you do so, but note that this spell does not require you to view and read the rune that
you're targeting. When the spell's casting time ends, you instantly receive flashes of insight
regarding the rune's nature, history, and purpose, including the following information.

_Age:_ You learn if the rune was placed within the last 24 hours, within the last month, within the
last year, within the last decade, within the last century, or prior to the last century.

_Insight:_ If you have cast rune trace on a magical rune, you gain a +5 bonus on all skill rolls and
checks to dispel, disable, or otherwise tamper with the rune.

_Language:_ You learn what language the character of the rune is taken from, or in the case of a
rune that has no language, you learn that it is a unique image.

_Purpose:_ You learn the general purpose of the rune (such as whether it's a decoration,
information, a magical defense, or a warning).
