+++
id = "ref/oath/undeath"
kind = "class_option"
title = "Oath against Undeath"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "undeath", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "61-62"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "detect-undead" },
  { anchor = "ghost-touch-aura", level = 3 },
  { anchor = "aura-of-life", level = 8 },
  { anchor = "superior-channeler", level = 11 },
]
trades = [
  { replaces = "Detect evil", feature = "detect-evil", by = ["detect-undead"] },
  { replaces = "3rd-level and 9th-level mercies", feature = "mercy", levels = [3, 9], by = ["ghost-touch-aura"] },
  { replaces = "Aura of resolve", feature = "aura-of-resolve", by = ["aura-of-life"] },
  { replaces = "Aura of justice", feature = "aura-of-justice", by = ["superior-channeler"] },
]
+++

A paladin with this oath vows to restore the natural state of death to any animate corpse she
encounters, and destroy the undead energy in the process. While a few paladins who take this oath
recognize that not all undead are evil, others are quite willing to purge neutral and good undead
along with all the evil ones.

**Deities:** Iomedae, Sarenrae, Torag.

## Detect Undead (Su) {#detect-undead}

This ability works like the standard paladin ability to [detect evil](ref/spell/detect-evil), except
as _[detect undead](ref/spell/detect-undead)_ instead of _[detect evil](ref/spell/detect-evil)_.
This ability replaces _[detect evil](ref/spell/detect-evil)_.

## Ghost Touch Aura (Su) {#ghost-touch-aura}

At 3rd level, the paladin's armor is treated as if it had the
_[ghost touch](ref/magic-enh/ghost-touch-armor)_ armor property. This does not affect the cost or
effect of any other abilities of the armor. At 9th level, this ability also applies to the paladin's
shield. This ability replaces the paladin's 3rd-level and 9th-level mercies.

## Aura of Life (Su) {#aura-of-life}

At 8th level, the paladin gains a +4 morale bonus on saves against attacks that grant
[negative levels](ref/rule/energy-drain-and-negative-levels) and saves to overcome negative levels.
Each ally within 10 feet of her gains a +2 morale bonus on these saves.

This ability functions only while the paladin is conscious, not if she is unconscious or dead. This
ability replaces aura of resolve.

## Superior Channeler (Su) {#superior-channeler}

At 11th level, a paladin can channel positive energy to harm undead by expending a single usage of
her lay on hands ability instead of two. This ability replaces aura of justice.

**Code of Conduct:** Destroy all undead. Put to rest the poor souls turned against their will.
Prevent the taint of undeath from spreading to the newly dead, blessing or burning the corpses as
necessary.

**Oath Spells:** 1st—_[sanctify corpse](ref/spell/sanctify-corpse)_\*;
2nd—_[darkvision](ref/spell/darkvision)_; 3rd—_[searing light](ref/spell/searing-light)_;
4th—_[halt undead](ref/spell/halt-undead)_.
