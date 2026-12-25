+++
id = "ref/spell/arrow-eruption"
kind = "spell"
title = "Arrow Eruption"
aon = "SpellDisplay.aspx?ItemName=Arrow%20Eruption"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "arrow_eruption", path = "json/spells.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "202"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (arrow or crossbow bolt)"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Area", value = "30-ft.-radius burst" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Creates duplicates of an arrow used to kill a creature in the previous round.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Arcanist, Hunter, Ranger, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (arrow or crossbow bolt)
Range: long (400 ft. + 40 ft./level)
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Area: 30-ft.-radius burst
Subschool: creation
:::

You create exact duplicates of the arrow or crossbow bolt you used to kill a creature in the
previous round and launch one at enemy creatures within a 30-foot radius of the corpse. You can
target one creature per caster level (maximum 15) within range of the burst and must make a single
attack roll and apply it to each arrow. These duplicate arrows possess all the intrinsic magical
properties of the arrow that killed the original creature as well as those passed on to it by your
bow. They also enjoy the full benefit of any bonuses or modifiers you applied to the attack from
other magical items, feats, and class or racial features. However, this spell cannot reproduce any
spells or other limited-use magical effects that you used to enhance that particular attack. This
includes such effects as the [true strike](ref/spell/true-strike) spell, as well as any area spell
you might have placed on the arrow by means of the arcane archer's imbue arrow class feature.
