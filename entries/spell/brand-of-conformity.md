+++
id = "ref/spell/brand-of-conformity"
kind = "spell"
title = "Brand of Conformity"
aon = "SpellDisplay.aspx?ItemName=Brand%20of%20Conformity"
source_ids = ["adventurers-guide", "path-of-the-hellknight"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "brand_of_conformity", path = "json/spells2.json" },
]
access = [
  { who = "ref/rule/aff-lawknights", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "97"
[[sources]]
publication = "path-of-the-hellknight"
page = "60"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["curse"]
levels = [
  { class = "Inquisitor", level = 1 },
]
casting_time = "1 round"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 day/level"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Brand suppresses racial and homeland languages. Never Common or Undercommon.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Inquisitor
Casting time: 1 round
Components: V, S, DF
Range: touch
Duration: 1 day/level
Saving throw: Fortitude negates
Spell resistance: yes
Target: creature touched
Descriptors: curse
:::

This spell etches the symbol of a nation, organization, or order on the target, dealing 1 point of
damage. The mark can be placed on any exposed portion of the creature, typically the head or
forearm. While branded in this way, the recipient loses the ability to speak or understand its
racial language and the language of its homeland or primary culture (if these are different). For
example, an elf raised among the Shoanti would lose Elven and Shoanti (if she knew both those
languages), while a halfling raised among dwarves would lose both Halfling and Dwarven (if she knew
both those languages). A gnome raised among gnomes would lose Gnome, but no other language. This
spell never suppresses Common or Undercommon, nor does it prevent spellcasting, though it may
prevent a target from speaking intelligibly if it suppresses all of the target's languages. A brand
of conformity can be hidden beneath clothing or removed by scraping it away (the latter deals 1d6
points of damage, though the brand returns if that damage is healed). In any event, the
language-suppression element of a brand of conformity continues to function even when hidden or
scraped away.
