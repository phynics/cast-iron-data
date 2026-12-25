+++
id = "ref/magic-enh/deadly"
kind = "item"
title = "Deadly"
source_ids = ["ultimate-equipment", "advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "deadly", path = "json/magic_enhancements.json" },
]
access = [
  { who = "ref/race/hobgoblin", strength = "typical" },
]
[[sources]]
publication = "ultimate-equipment"
page = "139"
[[sources]]
publication = "advanced-race-guide"
page = "124"

[fields]
kind = "item"
category = "Magic Special Abilities"
price = "+1 bonus"
weight = "-"
slot = "weapon quality"
aura = "faint necromancy"
caster_level = "5th"
+++

::: statblock
Aura: faint necromancy
CL: 5th
Slot: weapon quality
Price: +1 bonus
Weight: -
:::

This special ability can only be placed on melee weapons that normally deal nonlethal damage, such
as [whips](ref/eq-weapon/whip) and [saps](ref/eq-weapon/sap). All damage a deadly weapon deals is
normal (lethal) damage. A whip (or similar weapon that is not normally able to damage creatures with
armor or natural armor bonuses) with this special ability deals damage even to creatures with armor
or natural armor. On command, the weapon suppresses this ability until the wielder commands it to
resume.

### Construction

::: statblock
Requirements: [Craft Magic Arms and Armor](ref/feat/craft-magic-arms-and-armor), [inflict light wounds](ref/spell/inflict-light-wounds)
Cost: +1 bonus
:::
