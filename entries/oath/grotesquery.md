+++
id = "ref/oath/grotesquery"
kind = "class_option"
title = "Oath against Grotesquery"
source_ids = ["inner-sea-combat"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "grotesquery", path = "json/class_ability_oaths.json" },
]
access = [
  { who = "ref/faith/shelyn", strength = "common" },
]
[[sources]]
publication = "inner-sea-combat"
page = "15"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "beauty-unyielding", level = 3 },
  { anchor = "restore-true-beauty", level = 14 },
]
trades = [
  { replaces = "Divine health", feature = "divine-health", by = ["beauty-unyielding"] },
  { replaces = "Aura of faith", feature = "aura-of-faith", by = ["restore-true-beauty"] },
]
+++

For paladins of the Eternal Rose, beauty is synonymous with virtue, and it is the lens through which
all goodness is filtered. For champions of [Shelyn](ref/faith/shelyn), who are aware that aesthetics
is subjective, beauty is the form inviolate.

**Deity:** Shelyn.

## Beauty Unyielding (Su) {#beauty-unyielding}

At 3rd level, a paladin gains [spell resistance](ref/rule/spell-resistance) equal to 11 + her
paladin level, but only against non-harmless transmutation effects. This spell resistance can be
lowered as a standard action. Additionally, whenever the paladin would take Charisma damage or
suffer Charisma drain, she reduces the amount of damage or drain by 1 (minimum 0). This ability
replaces divine health.

## Restore True Beauty (Su) {#restore-true-beauty}

At 14th level, a paladin can expend two uses of her lay on hands ability to attempt to dispel any
non-harmless transmutation effect on a target, as
_[break enchantment](ref/spell/break-enchantment)_. Additionally, the paladin can expend two uses of
her lay on hands ability to remove all of the target's temporary
[Charisma damage](ref/rule/ability-damage-drain) and restore all points drained from its Charisma
score, as _[restoration](ref/spell/restoration)_. This ability replaces aura of faith.

**Code of Conduct:** Respect the innate beauty in all things, and strive to preserve it from
corruption and perversion. Never willfully cause damage to crafted objects or works of art, nor
cause a creature or object to be deformed in any way.

**Oath Spells:** 1st—_sanctuary_; 2nd—_make whole_; 3rd—_banish seeming_; 4th—_true form_.
