+++
id = "ref/oath/fiends"
kind = "class_option"
title = "Oath against Fiends"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fiends", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "61"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "anchoring-aura", level = 8 },
  { anchor = "holy-vessel", level = 9 },
]
trades = [
  { replaces = "Aura of resolve", feature = "aura-of-resolve", by = ["anchoring-aura"] },
  { replaces = "The mercy gained at 9th level", feature = "mercy", levels = [9], by = ["holy-vessel"] },
]
+++

A paladin who takes an oath against [demons](ref/family/demon), [devils](ref/family/devil),
[daemons](ref/family/daemon), and other evil outsiders is constantly on the lookout for malicious
fiendish insurgence into the world, and faces it with swift and unwavering defiance. Often she works
closely with [inquisitors](ref/class/inquisitor), searching for signs of outsider manipulation and
possession.

**Deities:** Iomedae, Sarenrae, Torag.

## Anchoring Aura (Su) {#anchoring-aura}

At 8th level, a paladin's aura hampers extradimensional travel by evil outsiders. The aura extends
20 feet from the paladin. Evil outsiders attempting to use abilities such as
_[dimension door](ref/spell/dimension-door)_, _[plane shift](ref/spell/plane-shift)_, or
_[teleport](ref/spell/teleport)_ to leave or enter the aura must succeed at a Will save (DC 10 + 1/2
the paladin's level + the paladin's Charisma modifier); failure means the ability does not function,
as if the outsider were affected by _[dimensional anchor](ref/spell/dimensional-anchor)_. The aura
functions only while the paladin is conscious, not if she is unconscious or dead.

Alternatively, as an immediate action, the paladin can expend one use of her smite evil ability to
target an evil outsider within 30 feet with _[dimensional anchor](ref/spell/dimensional-anchor)_. A
targeted _[dimensional anchor](ref/spell/dimensional-anchor)_ persists even if the paladin is
unconscious or dead.

This ability replaces aura of resolve.

## Holy Vessel (Su) {#holy-vessel}

At 9th level, a paladin whose divine bond is with a weapon can also use her divine bond to augment
her armor or shield with enhancement bonuses, or add any of the following armor or shield
properties: _[bashing](ref/magic-enh/bashing)_, _[fortification](ref/magic-enh/fortification)_, and
_[spell resistance](ref/magic-enh/spell-resistance)_. Adding these properties consumes an amount of
bonus equal to the property's cost (see
[Tables 15–4 and 15–5 in the _Core Rulebook_](ref/rule/magic-armor)). She can divide her bonuses
from the divine bond ability among her weapon, armor, and shield as she sees fit. This ability has
no effect for a paladin whose divine bond is with a mount. This ability replaces the mercy gained at
9th level.

**Code of Conduct:** Never suffer an evil outsider to live if it is in your power to destroy it.
Banish fiends you cannot kill. Purge the evil from those possessed by fiends.

**Oath Spells:** 1st—_[resist energy](ref/spell/resist-energy)_;
2nd—_[detect thoughts](ref/spell/detect-thoughts)_;
3rd—_[invisibility purge](ref/spell/invisibility-purge)_;
4th—_[plane shift](ref/spell/plane-shift)_.
