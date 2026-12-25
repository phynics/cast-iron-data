+++
id = "ref/blrgbloodline/shadow"
kind = "class_option"
title = "Shadow"
source_ids = ["blood-of-shadows"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shadow", path = "json/class_ability_bloodrager_bloodlines.json" },
]
access = [
  { who = "ref/race/drow", strength = "common" },
]
[[sources]]
publication = "blood-of-shadows"
page = "16"

[fields]
kind = "class_option"
group = "bloodrager-bloodline"
features = [
  { anchor = "shadow-vision", level = 1 },
  { anchor = "shades-of-rage", level = 4 },
  { anchor = "strength-of-shadows", level = 8 },
  { anchor = "strike-through-shadow", level = 12 },
  { anchor = "shadow-door", level = 16 },
  { anchor = "shadow-warrior", level = 20 },
]
+++

## Shadow Bloodline

Because of your heritage, you can move and see through shadows as if you are part of them. Your fury
absorbs light, warmth, and strength.

**Bonus Feats:** [Blind-Fight](ref/feat/blind-fight), [Combat Reflexes](ref/feat/combat-reflexes),
[Improved Initiative](ref/feat/improved-initiative),
[Lightning Reflexes](ref/feat/lightning-reflexes), [Quick Draw](ref/feat/quick-draw),
[Step Up](ref/feat/step-up).

**Bonus Spells:** _[Ray of enfeeblement](ref/spell/ray-of-enfeeblement)_ (7th),
_[darkvision](ref/spell/darkvision)_ (10th), _[deeper darkness](ref/spell/deeper-darkness)_ (13th),
_[shadow conjuration](ref/spell/shadow-conjuration)_ (16th).

### Bloodline Powers

Your bloodline gives you powers over light and darkness.

## Shadow Vision (Su) {#shadow-vision}

While bloodraging, you gain [low-light vision](ref/rule/low-light-vision) if you don't already have
it. If you already have low-light vision, you gain [darkvision](ref/rule/darkvision) to a distance
of 30 feet. At 10th level, you gain [darkvision](ref/rule/darkvision) with a range of 30 feet, or
add 30 feet to the range of your darkvision if you already have it.

## Shades of Rage (Su) {#shades-of-rage}

At 4th level, whenever you enter a bloodrage, the [light level](ref/rule/vision-and-light) within 30
feet of you decreases by one step. Natural light is always affected, but magical illumination
dispels this ability if the caster of the light effect succeeds at a caster level check against a DC
equal to 10 + your class level.

## Strength of Shadows (Su) {#strength-of-shadows}

At 8th level, you gain cold [resistance](ref/umr/resistance) 10. Your melee attacks deal additional
cold damage equal to the critical multiplier of the weapon you use. At 13th level, your cold
resistance increases to 20. At 18th level, you become [immune](ref/umr/immunity) to cold damage.

## Strike Through Shadow (Su) {#strike-through-shadow}

At 12th level, you can declare a single melee attack as a strike through shadow. This attack moves
through its target's shadow and strikes from below or inside its armor. You make this attack against
the target's touch AC. You can use this ability once per day, plus an additional time per day each
at 15th and 18th levels.

## Shadow Door (Su) {#shadow-door}

At 16th level, you can take any part of your movement through shadows, teleporting to another
location within 60 feet. This ability functions as _[dimension door](ref/spell/dimension-door)_,
except you can't use shadow door in brightly lit areas. You can teleport in this manner a total of
10 feet per class level each day.

## Shadow Warrior (Su) {#shadow-warrior}

At 20th level, you become shadow and fury personified. You see perfectly in natural and magical
darkness. Whenever you deal hit point damage with a spell or attack, you also deal 2 points of
[Strength damage](ref/rule/ability-damage-drain) to each creature that took damage.
