+++
id = "ref/spell/peace-bond"
kind = "spell"
title = "Peace Bond"
aon = "SpellDisplay.aspx?ItemName=Peace%20Bond"
source_ids = ["heroes-of-the-streets"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "peace_bond", path = "json/spells7.json" },
]
[[sources]]
publication = "heroes-of-the-streets"
page = "31"

[fields]
kind = "spell"
school = "abjuration"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Cleric", level = 1 },
  { class = "Druid", level = 1 },
  { class = "Hunter", level = 1 },
  { class = "Inquisitor", level = 1 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 1 },
  { class = "Shaman", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Warpriest", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a glass cube)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Area", value = "one or more 5-ft. cubes, no two of which can be more than 30 ft. apart" },
]
duration = "1 minute/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Runes shield 5-ft. cubes from your area spells. Spells to 3rd level; up to 5 runes.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 1: Arcanist, Bard, Cleric, Druid, Hunter, Inquisitor, Oracle, Paladin, Shaman, Skald, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a glass cube)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: none
Spell resistance: no
Area: one or more 5-ft. cubes, no two of which can be more than 30 ft. apart
:::

This spell creates one glowing rune of peace, plus one per 2 caster levels above 1st (to a maximum
of five runes at 9th level). An identical symbol appears on your forehead for the duration of the
spell and cannot be disguised (though it is visible only if you are visible). Each rune illuminates
a 5-foot cube, preventing any spell you cast of up to 3rd level and that has a defined area (as
opposed to targets or an effect) from entering or affecting the 5-foot cube. For example, creatures
and items within any square affected by peace bond take no damage from a fireball you cast. However,
if you cast stinking cloud, the noxious vapors are an effect and enter such cubes normally. This
spell does not break line of effect within any other spells you cast; it simply negates all effects
of your 1st-, 2nd- and 3rd-level area spells within the peace bond's area. Peace bond offers no
protection against your [spell-like abilities](ref/umr/spell-like-abilities) or supernatural area
effects.
