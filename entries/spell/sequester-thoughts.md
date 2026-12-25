+++
id = "ref/spell/sequester-thoughts"
kind = "spell"
title = "Sequester Thoughts"
aon = "SpellDisplay.aspx?ItemName=Sequester%20Thoughts"
source_ids = ["pathfinder-society-field-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sequester_thoughts", path = "json/spells15.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-field-guide"
page = "58"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "10 minutes"
components = "V, S, M (a gemstone worth at least 500 gp)"
range = "personal"
effects = [
  { label = "Target", value = "one willing creature" },
]
duration = "permanent until discharged (see text)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Move an event or topic from a memory into a gem. Breaking the gem can return it.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 3: Bard, Skald\
5: Arcanist, Sorcerer, Wizard
Casting time: 10 minutes
Components: V, S, M (a gemstone worth at least 500 gp)
Range: personal
Duration: permanent until discharged (see text)
Saving throw: none
Spell resistance: no
Target: one willing creature
Subschool: compulsion
Descriptors: mind-affecting
:::

Sequester thoughts allows you to erase a creature's memory of either an event lasting not more than
1 minute per caster level or all of its knowledge about a single topic (using the GM's discretion as
to what constitutes a single topic). For example, you could erase a single battle from a creature's
memory, or all knowledge of a plot to assassinate a king. The memories you remove are stored within
the gem used at the time of casting. If the gem is shattered, the memories return to the creature as
long as the two are within 30 feet of each other. Once sequester thoughts has been cast, the spell
remains active on the gem and can be dispelled (which shatters it). No portion of the spell remains
active on the target creature, and the target does not radiate magic as a consequence of the spell,
nor can its memories be returned by dispelling the creature or subjecting it to antimagic. If the
gem is shattered or dispelled out of range from the creature, the thoughts sequestered within are
forever lost save by the use of [wish](ref/spell/wish), [miracle](ref/spell/miracle), or the like.

Sequester thoughts protects against [detect thoughts](ref/spell/detect-thoughts),
[zone of truth](ref/spell/zone-of-truth), [discern lies](ref/spell/discern-lies), and similar spells
where the memories removed are concerned, though careful questioning may reveal the gaps in the
creature's memory, or that it has been affected by the spell. Note that the creature itself does not
remember any details of what memories were removed until the gem is broken.
