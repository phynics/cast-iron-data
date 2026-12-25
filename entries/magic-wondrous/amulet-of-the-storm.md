+++
id = "ref/magic-wondrous/amulet-of-the-storm"
kind = "item"
title = "Amulet of the Storm"
source_ids = ["adventurers-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "amulet_of_the_storm", path = "json/magic_wondrous_neck.json" },
]
access = [
  { who = "ref/rule/aff-storms", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "184"

[fields]
kind = "item"
category = "Wondrous Items"
price = "36,000 gp"
weight = "-"
slot = "neck"
aura = "moderate abjuration"
caster_level = "11th"
+++

::: statblock
Aura: moderate abjuration
CL: 11th
Slot: neck
Price: 36,000 gp
Weight: -
:::

Carved from a single piece of reddish coral, this small amulet is shaped into a swirling,
counter-clockwise spiral centered behind a leaf. The design and creation of these amulets is
credited to the original [Storm Kindlers](ref/rule/aff-storms), and they are rarely found outside of
Garund.

When worn, the amulet provides energy resistance 5 against cold and electricity. If the wearer
worships [Gozreh](ref/faith/gozreh), the energy resistances both increase to 10. The wearer
automatically identifies spells with the air, electricity, or water descriptor that are cast in her
presence, as if she had succeeded at a [Spellcraft](ref/skill/spellcraft) check to do so.

Once per day as an immediate action, the wearer of an amulet of the storm can attempt to
[counterspell](ref/rule/counterspells) any spell containing the air, electricity, or water
descriptor as if the wearer were casting _[dispel magic](ref/spell/dispel-magic)._ If this
counterspell attempt is successful, it redirects the magical energy back at the caster in the form
of bolts of lightning, dealing 1d6 points of electricity damage per level of the spell that was
countered to the spell's original caster. A successful DC 18 Reflex save halves this damage.

### Construction

::: statblock
Requirements: [Craft Wondrous Item](ref/feat/craft-wondrous-item), [dispel magic](ref/spell/dispel-magic), [protection from energy](ref/spell/protection-from-energy), creator must be a worshiper of Gozreh
Cost: 18,000 gp
:::
