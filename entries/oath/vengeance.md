+++
id = "ref/oath/vengeance"
kind = "class_option"
title = "Oath of Vengeance"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vengeance", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "63"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "channel-wrath" },
  { anchor = "powerful-justice", level = 11 },
]
trades = [
  { replaces = "Channel positive energy", feature = "channel-positive-energy", by = ["channel-wrath"] },
  { replaces = "Aura of justice", feature = "aura-of-justice", by = ["powerful-justice"] },
]
+++

While all paladins uphold the principals of law and good, sometimes these ideas must have a ruthless
and dangerous side. It often falls upon a paladin to bring justice in the form of vengeance upon
heinous transgressors against law and good. These oathbound paladins are always on the hunt for
those who have perpetrated evil, and are the instrument of Heaven's most definitive and implacable
judgment.

**Deities:** Iomedae, Torag.

## Channel Wrath (Su) {#channel-wrath}

When an oathbound paladin reach 4th level, she can spend two uses of her lay on hands ability to
gain an extra use of smite evil that day. This ability has no effect for a paladin who does not have
the smite evil ability. This ability replaces channel positive energy.

## Powerful Justice (Su) {#powerful-justice}

At 11th level, an oathbound paladin may spends one use of her smite evil ability to grant her allies
within 10 feet the ability to smite evil, except they only gain the paladin's bonus to damage, not
her smite's attack bonus or ability to bypass DR. This ability replaces aura of justice.

**Code of Conduct:** Never let lesser evils distract you from your pursuit of just vengeance.

**Oath Spells:** 1st—_[wrath](ref/spell/wrath)_\*\*; 2nd—_[confess](ref/spell/confess)_\*\*;
3rd—_[blessing of fervor](ref/spell/blessing-of-fervor)_\*\*;
4th—_[order's wrath](ref/spell/orders-wrath)_.
