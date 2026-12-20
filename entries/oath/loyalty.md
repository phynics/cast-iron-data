+++
id = "ref/oath/loyalty"
kind = "class_option"
title = "Oath of Loyalty"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "loyalty", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "63"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "loyal-oath", level = 1 },
  { anchor = "loyal-guardian", level = 8 },
]
trades = [
  { replaces = "Smite evil", feature = "smite-evil", by = ["loyal-oath"] },
]
+++

To most paladins, their word is everything. When they say something, it will be done. Those who take
this oath put that ideal to the test every day. The oathbound paladin's word is a promise, a sacred
bond, and also greater power in the cause of law and good. She is careful with her words, lest she
agree to something she cannot fully support.

**Deities:** Abadar, Iomedae, Sarenrae, Shelyn, Torag.

## Loyal Oath (Su) {#loyal-oath}

Starting at 1st level, once per day as a swift action, an oathbound paladin can choose a willing
creature within line of sight as the target of her loyal oath. When the paladin is adjacent to the
target of her loyal oath, she grants the target a sacred bonus on saving throws and to Armor Class
equal to the paladin's Charisma bonus. The loyal oath lasts 1 minute, or until the paladin dismisses
it (a free action) or discharges it (see below), whichever comes first.

If the target is struck by an enemy and the paladin is adjacent to that enemy, as an immediate
action she may make a single melee attack against that enemy; making this attack ends the loyal
oath. At 4th level and every three levels thereafter, the paladin may use her loyal oath one
additional time per day. This ability replaces smite evil.

## Loyal Guardian (Su) {#loyal-guardian}

At 8th level, whenever the target of the paladin's loyal oath is hit with a melee or ranged attack,
if the paladin is adjacent to the target, she can spend an immediate action to have the attack
automatically hit her instead of the intended target. This ends the loyal oath.

**Code of Conduct:** Keep all promises. Never make an oath or promise lightly. Never go back on an
oath.

**Oath Spells:** 1st—_[wrath](ref/spell/wrath)_\*\*; 2nd—_[aid](ref/spell/aid)_;
3rd—_[helping hand](ref/spell/helping-hand)_; 4th—_[sending](ref/spell/sending)_.
