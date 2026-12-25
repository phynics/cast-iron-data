+++
id = "ref/spell/transmute-golem"
kind = "spell"
title = "Transmute Golem"
aon = "SpellDisplay.aspx?ItemName=Transmute%20Golem"
source_ids = ["arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "transmute_golem", path = "json/spells10.json" },
]
[[sources]]
publication = "arcane-anthology"
page = "22"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
levels = [
  { class = "Alchemist", level = 6 },
  { class = "Arcanist", level = 9 },
  { class = "Investigator", level = 6 },
  { class = "Sorcerer", level = 9 },
  { class = "Wizard", level = 9 },
]
casting_time = "8 hours"
components = "V, S, M (powdered metals with a variable cost, see text)"
range = "touch"
effects = [
  { label = "Target", value = "golem touched" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Turn a willing golem into another kind of golem. Costs 150% of the price difference.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 6: Alchemist, Investigator\
9: Arcanist, Sorcerer, Wizard
Casting time: 8 hours
Components: V, S, M (powdered metals with a variable cost, see text)
Range: touch
Duration: instantaneous
Saving throw: none
Spell resistance: no
Target: golem touched
Subschool: polymorph
:::

You turn one type of golem into another. The golem must be willing - it must be commanded to
transform by its master or must be a creature able to make informed decisions that opts to submit to
the spell. You must provide various powdered metals with a value equal to 150% of the difference in
creation costs between the old and new type of golem, even if the new golem type is cheaper to
create. Both types of golems must share the same subtypes, if any. You cannot transmute a golem into
a new type of golem with a CR higher than your caster level.

If all of these conditions are satisfied, the old golem completely changes to the new golem type.
Its abilities and statistics are identical to one of the new golem type, including its magic
immunities and special attacks. The new golem is still affected by any damage or conditions it
suffered before the spell was cast.
