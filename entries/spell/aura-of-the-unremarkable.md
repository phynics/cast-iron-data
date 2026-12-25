+++
id = "ref/spell/aura-of-the-unremarkable"
kind = "spell"
title = "Aura of the Unremarkable"
aon = "SpellDisplay.aspx?ItemName=Aura%20of%20the%20Unremarkable"
source_ids = ["ultimate-intrigue", "cheliax-empire-of-devils"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aura_of_the_unremarkable", path = "json/spells.json" },
]
access = [
  { name = "Cheliax", strength = "common" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "204"
[[sources]]
publication = "cheliax-empire-of-devils"
page = "22"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 3 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 3 },
  { class = "Psychic", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a white feather)"
range = "30 ft."
effects = [
  { label = "Target", value = "non-allied creatured within a 30-ft. emanation" },
]
duration = "1 minute/level (d) and instantaneous"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Make actions seem mundane to nearby creatures.", publication = "ultimate-intrigue", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 2: Medium\
3: Bard, Mesmerist, Psychic, Skald\
4: Arcanist, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a white feather)
Range: 30 ft.
Duration: 1 minute/level (d) and instantaneous
Saving throw: Will negates
Spell resistance: yes
Target: non-allied creatured within a 30-ft. emanation
Subschool: compulsion
Descriptors: mind-affecting
:::

An invisible sphere of magic surrounds you, clouding the minds of creatures in the area so they
regard even the strangest actions as innocuous. For example, if you and your allies are beating a
member of the city guard for information, creatures within the area don't think this is unusual or
cause for alarm; if your ally is aiming a crossbow at the queen from a balcony, the affected
creatures accept this as normal and unworthy of concern. Any hostile actions by you or your allies
against a creature or its allies break the effect of the spell for that creature. When the spell
ends (or when the affected creatures move outside of the range of the emanation), observers see
things normally but altered perceptions from the earlier events remain. Each mention of the events
as noteworthy (such as being questioned about them by an authority figure) allows the target another
Will save to break the effect and remember things normally.
