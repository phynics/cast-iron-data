+++
id = "ref/spell/symbol-of-debauchery"
kind = "spell"
title = "Symbol of Debauchery"
aon = "SpellDisplay.aspx?ItemName=Symbol%20of%20Debauchery"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "symbol_of_debauchery", path = "json/spells10.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/symbol-of-death" },
]
[[sources]]
publication = "inner-sea-gods"
page = "243"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["emotion", "mind-affecting"]
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Bard", level = 6 },
  { class = "Cleric", level = 8 },
  { class = "Oracle", level = 8 },
  { class = "Skald", level = 6 },
  { class = "Sorcerer", level = 8 },
  { class = "Witch", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "10 minutes"
components = "V, S, M (a set of bull genitals and powdered ruby worth 5,000 gp)"
range = "0 ft.; see text"
effects = [
  { label = "Effect", value = "one symbol" },
]
duration = "see text"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Rune fills creatures within 60 ft. with lust. They rush to caress the nearest one.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 6: Bard, Skald\
8: Arcanist, Cleric, Oracle, Sorcerer, Witch, Wizard
Casting time: 10 minutes
Components: V, S, M (a set of bull genitals and powdered ruby worth 5,000 gp)
Range: 0 ft.; see text
Duration: see text
Saving throw: Will negates
Spell resistance: yes
Effect: one symbol
Subschool: compulsion
Descriptors: emotion, mind-affecting
:::

You conjure a sizable symbol into being, a rune suggestive of bloated bodies, flung food, and
flowing wine. This spell functions as [symbol of death](ref/spell/symbol-of-death), except that all
creatures within 60 feet of the symbol of debauchery are instead filled with lust for the nearest
conscious creature. This effect lasts for 1 round per caster level, even after creatures leave the
symbol's area of effect. Affected creatures are compelled to rush to the nearest creature in order
to caress and kiss it, and may take no other actions. Each creature receives a single Will save when
the symbol of debauchery is triggered to negate the effect. If no other creatures are visible, an
affected creature may act normally.
