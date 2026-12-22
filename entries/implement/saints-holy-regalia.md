+++
id = "ref/implement/saints-holy-regalia"
kind = "class_option"
title = "Saint's Holy Regalia (Panoply)"
source_ids = ["psychic-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "saints_holy_regalia", path = "json/class_ability_implements.json" },
]
[[sources]]
publication = "psychic-anthology"
page = "27"

[fields]
kind = "class_option"
group = "occultist-implement"
features = [
  { anchor = "font-of-healing" },
  { anchor = "restoring-touch" },
  { anchor = "guardian-aura" },
  { anchor = "martyr-s-benediction" },
  { anchor = "rebuke-anathema" },
]
+++

## Saint's Holy Regalia

This panoply is associated with devoted members of a good-aligned faith and the power of belief.

**Associated Implements:** Censer ([conjuration](ref/implement/conjuration)) and holy symbol
([abjuration](ref/implement/abjuration)).

### Resonant Power

Each time the occultist invests mental focus into all of the associated implements, the panoply
grants the following resonant power. The panoply's bearer gains the benefits of this power until the
occultist refreshes his focus.

## Font of Healing (Su) {#font-of-healing}

The panoply grants you mastery over healing magic. When you cast a cure spell (a spell with the
"cure" in its name), you restore 1 additional hit point for every 3 points of total mental focus
invested in all of the associated implements, to a maximum bonus equal to half the occultist's
level. This doesn't apply to damage dealt to undead with the spell.

### Base Focus Power

All occultists who learn to use this panoply gain the following focus power.

## Restoring Touch (Sp) {#restoring-touch}

As a standard action, you can expend 2 points of mental focus to cure a living creature you touch of
temporary [ability damage](ref/rule/ability-damage-drain). You cure 1 point of temporary ability
damage to a single ability score [for every 3 occultist levels](ref/misc/fractions-and-rounding) you
have. At 10th level, you can expend an additional point of mental focus to instead restore the same
amount of permanent ability drain.

### Focus Powers

In addition to the base focus power, occultists who learn to use this panoply can select the
following focus powers when choosing powers gained from their focus powers class feature.

## Guardian Aura (Sp) {#guardian-aura}

As a full-round action, you can expend 3 points of mental focus to emit a 20-foot-radius aura of
protection that lasts for 1 minute. You and your allies within the aura gain a sacred bonus to AC
equal to [1/4](ref/misc/fractions-and-rounding) of your occultist level (minimum +1). Your speed is
reduced to 10 feet while this power is active, but you can dismiss it as a free action.

## Martyr's Benediction (Sp) {#martyr-s-benediction}

As an immediate action when you would be reduced to fewer than 0 hit points or killed (including by
effects that kill without dealing damage, such as _[phantasmal killer](ref/spell/phantasmal-killer)_
and _[power word kill](ref/spell/power-word-kill)_), you can expend 1 point of mental focus to
restore a number of hit points equal to 1d8 + your occultist level to all allies (other than you)
within 30 feet. In addition, if any healed ally is under a fear effect, she can immediately attempt
a new saving throw to end it.

## Rebuke Anathema (Sp) {#rebuke-anathema}

As a standard action, you can present the holy symbol used as the panoply's associated implement and
expend 2 points of mental focus to keep a single creature at bay. Your alignment must be within one
step of that of the holy symbol's deity, and the creature's alignment must be more than one step
away from both your alignment and the deity's alignment. If neither is the case, this power is
ineffective and the spent mental focus is wasted. If the target creature fails a Will save, it can't
move toward you for a number of rounds equal to your occultist level.
