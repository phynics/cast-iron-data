+++
id = "ref/inquisition/possession"
kind = "class_option"
title = "Possession"
source_ids = ["blood-of-fiends"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "possession", path = "json/class_ability_inquisitions.json" },
]
access = [
  { who = "ref/race/tiefling", strength = "typical" },
]
[[sources]]
publication = "blood-of-fiends"
page = "27"

[fields]
kind = "class_option"
group = "inquisition"
features = [
  { anchor = "self-control" },
  { anchor = "beast-ride", level = 4 },
  { anchor = "body-snatch", level = 10 },
]
+++

**Deities:** [Calistria](ref/faith/calistria), [Lamashtu](ref/faith/lamashtu),
[Nethys](ref/faith/nethys), [Norgorber](ref/faith/norgorber), [Urgathoa](ref/faith/urgathoa).

### Granted Powers

You can invade the bodies of lesser beings and command them to bend to your will.

## Self-Control (Ex) {#self-control}

You possess remarkable control over your own body, and gain a +2 competence bonus on saving throws
made against enchantment spells of the charm or compulsion subschool.

## Beast Ride (Su) {#beast-ride}

At 4th level, once per day as a standard action, you can vacate your body and inhabit that of any
creature belonging to the animal type within 30 feet for a number of rounds up to your inquisitor
level. While you are possessing an animal in this way, your own body becomes helpless and unaware.
You can travel any distance from your body so long as you remain on the same plane, and can return
to your own body as a free action at any time. If the animal or your body takes damage, or you
attempt to make the animal attack or do anything out of character, the effect immediately ends and
you return to your own body.

## Body Snatch (Sp) {#body-snatch}

At 10th level, once per day as an immediate action upon falling unconscious because of dropping
below 0 hit points, you can cast your soul from your body and attempt to occupy the body of another
creature within 30 feet. This ability otherwise functions identically to
_[magic jar](ref/spell/magic-jar)_ except that your actual body serves as the receptacle and you
suppress the consciousness of your target rather than casting it out. Your body continues to
[bleed as normal](ref/misc/dying) unless it is somehow stabilized, and if its hit points drop to a
negative number equal to your Constitution score, the _[magic jar](ref/spell/magic-jar)_ effect
prematurely ends and you die as normal.
