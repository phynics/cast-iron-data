+++
id = "ref/discipline/bleaching"
kind = "class_option"
title = "Bleaching"
source_ids = ["heroes-from-the-fringe"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bleaching", path = "json/class_ability_disciplines.json" },
]
access = [
  { who = "ref/race/gnome", strength = "typical" },
]
[[sources]]
publication = "heroes-from-the-fringe"
page = "18"

[fields]
kind = "class_option"
group = "psychic-discipline"
features = [
  { anchor = "draining-touch" },
  { anchor = "emotionally-distant", level = 5 },
  { anchor = "drain-vibrancy", level = 13 },
]
+++

You draw power from a void in your emotions, a yawning and empty chasm where your hopes and dreams
and fears should be. It is very rare for any creature besides a [gnome](ref/race/gnome) to have this
psychic discipline—usually a bleachling or a gnome with a particularly strong fear of the
Bleaching—but in occasional cases members of other races have been known to develop such a strong
nihilistic ennui or depression that they can tap into the vitality-draining effects of this
discipline as well.

**Phrenic Pool Ability:** Wisdom.

### Bonus Spells

_[decrepit disguise](ref/spell/decrepit-disguise)_ (OA) (1st),
_[steal voice](ref/spell/steal-voice)_ (UM) (4th), _[cup of dust](ref/spell/cup-of-dust)_ (APG)
(6th), _[enervation](ref/spell/enervation)_ (8th), _[pessimism](ref/spell/pessimism)_ (HA) (10th),
_[disintegrate](ref/spell/disintegrate)_ (12th),
_[waves of exhaustion](ref/spell/waves-of-exhaustion)_ (14th),
_[greater spell immunity](ref/spell/spell-immunity-greater)_ (16th),
_[energy drain](ref/spell/energy-drain)_ (18th).

**Discipline Powers:** Your emotional malaise combines with your psychic ability to allow you to
drain the vibrancy from the world around you.

## Draining Touch {#draining-touch}

As a standard action, you can make a melee touch attack to drain vitality from a creature. If the
attack hits, the target must succeed at a Fortitude save (DC = 10 + half your psychic level + your
Wisdom modifier) or take 1d2 points of [Charisma damage](ref/rule/ability-damage-drain). If a
creature is affected, the colors of its skin, hair, and eyes dull and become less vibrant. Whether
or not the save is successful, a creature cannot be the target of this power again for 24 hours. You
regain 1 point in your phrenic pool each time you successfully drain a creature this way. You can
use this ability a number of times per day equal to your Wisdom modifier.

## Emotionally Distant {#emotionally-distant}

At 5th level, your emotions have atrophied such that you rarely have any genuine feelings at all.
You gain a +4 bonus on saving throws to resist charm, emotion, and fear effects.

## Drain Vibrancy {#drain-vibrancy}

At 13th level, you can drain the color and vitality from the world around you. Three times per day,
as a standard action you can drain vibrancy within a 30-foot radius, causing the area and all
creatures within it to become pale and sallow. Each living creature in the area must succeed at a
Fortitude save (DC = 10 + half your psychic level + your Wisdom modifier) or take 1 temporary
[negative level](ref/rule/energy-drain-and-negative-levels) as their life force drains away. If
you're at least 17th level, a creature that fails its saving throw takes 2 temporary negative levels
instead.
