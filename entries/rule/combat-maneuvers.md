+++
id = "ref/rule/combat-maneuvers"
kind = "rule"
title = "Combat Maneuvers"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "combat_maneuvers", path = "json/rules_combat01.json" },
]
[[sources]]
publication = "core-rulebook"
page = "198"

[fields]
kind = "list_row"
list = "stat_term"
summary = { text = "CMB is added to maneuver rolls, such as trip or grapple. CMD is the DC against maneuvers.", written = true }
+++

During combat, you can attempt to perform a number of maneuvers that can hinder or even cripple your
foe, including bull rush, disarm, grapple, overrun, sunder, and trip. Although these maneuvers have
vastly different results, they all use a similar mechanic to determine success.

**Combat Maneuver Bonus:** Each character and creature has a Combat Maneuver Bonus (or CMB) that
represents its skill at performing combat maneuvers. A creature's CMB is determined using the
following formula:

> CMB = Base attack bonus + Strength modifier + special size modifier

Creatures that are size Tiny or smaller use their Dexterity modifier in place of their Strength
modifier to determine their CMB. The special size modifier for a creature's Combat Maneuver Bonus is
as follows: Fine -8, Diminutive -4, Tiny -2, Small -1, Medium +0, Large +1, Huge +2, Gargantuan +4,
Colossal +8. Some feats and abilities grant a bonus to your CMB when performing specific maneuvers.

**Performing a Combat Maneuver:** When performing a combat maneuver, you must use an action
appropriate to the maneuver you are attempting to perform. While many combat maneuvers can be
performed as part of an attack action, full-attack action, or attack of opportunity (in place of a
melee attack), others require a specific action. Unless otherwise noted, performing a combat
maneuver provokes an attack of opportunity from the target of the maneuver. If you are hit by the
target, you take the damage normally and apply that amount as a penalty to the attack roll to
perform the maneuver. If your target is immobilized, unconscious, or otherwise incapacitated, your
maneuver automatically succeeds (treat as if you rolled a natural 20 on the attack roll). If your
target is stunned, you receive a +4 bonus on your attack roll to perform a combat maneuver against
it.

When you attempt to perform a combat maneuver, make an attack roll and add your CMB in place of your
normal attack bonus. Add any bonuses you currently have on attack rolls due to spells, feats, and
other effects. These bonuses must be applicable to the weapon or attack used to perform the
maneuver. The DC of this maneuver is your target's Combat Maneuver Defense. Combat maneuvers are
attack rolls, so you must roll for [concealment](ref/rule/concealment) and take any other penalties
that would normally apply to an attack roll.

**Combat Maneuver Defense:** Each character and creature has a Combat Maneuver Defense (or CMD) that
represents its ability to resist combat maneuvers. A creature's CMD is determined using the
following formula:

> CMD = 10 + Base attack bonus + Strength modifier + Dexterity modifier + special size modifier

|Size|Special Size Modifier|
| --- | --- |
|Fine|-8|
|Diminutive|-4|
|Tiny|-2|
|Small|-1|
|Medium|+0|
|Large|+1|
|Huge|+2|
|Gargantuan|+4|
|Colossal|+8|

Some feats and abilities grant a bonus to your CMD when resisting specific maneuvers. A creature can
also add any circumstance, deflection, dodge, insight, luck, morale, profane, and sacred bonuses to
AC to its CMD. Any penalties to a creature's AC also apply to its CMD. A flat-footed creature does
not add its Dexterity bonus to its CMD.

**Determine Success:** If your attack roll equals or exceeds the CMD of the target, your maneuver is
a success and has the listed effect. Some maneuvers, such as bull rush, have varying levels of
success depending on how much your attack roll exceeds the target's CMD. Rolling a natural 20 while
attempting a combat maneuver is always a success (except when attempting to escape from bonds),
while rolling a natural 1 is always a failure.

::: entry-link
target = "ref/rule/bull-rush"
title = "Bull Rush"
:::

::: entry-link
target = "ref/rule/dirty-trick"
title = "Dirty Trick"
:::

::: entry-link
target = "ref/rule/disarm"
title = "Disarm"
:::

::: entry-link
target = "ref/rule/drag"
title = "Drag"
:::

::: entry-link
target = "ref/rule/grapple"
title = "Grapple"
:::

::: entry-link
target = "ref/rule/overrun"
title = "Overrun"
:::

::: entry-link
target = "ref/rule/reposition"
title = "Reposition"
:::

::: entry-link
target = "ref/rule/steal"
title = "Steal"
:::

::: entry-link
target = "ref/rule/sunder"
title = "Sunder"
:::

::: entry-link
target = "ref/rule/trip"
title = "Trip"
:::
