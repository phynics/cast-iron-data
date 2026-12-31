+++
id = "ref/rule/hierarchy-of-attack-effects"
kind = "rule"
title = "Hierarchy of Attack Effects"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hierarchy_of_attack_effects", path = "json/rules_adv_magic01.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "135"

[fields]
kind = "none"
+++

When it comes to attack spells, there is a clear hierarchy of what kinds of effects are better than
others. Here are the attack effects in order of best effect to worst, assuming all other factors
(specific immunities, number of targets affected, and so on) are equal.

**Control:** A control spell puts an opponent under your control, turning him into an ally or at
least keeping him from being an active enemy for a while. This is the best kind of attack spell
because not only does it negate an opponent (the same effect as a kill or incapacitate spell), but
it also creates a new ally that the caster can turn against his other opponents. Many of the more
powerful enchantment spells are control spells, though their drawback is that they tend to be
all-or-nothing (if the creature saves, it's completely unaffected by the spell). Examples of control
spells are [charm monster](ref/spell/charm-monster), [charm person](ref/spell/charm-person),
[confusion](ref/spell/confusion), [dominate monster](ref/spell/dominate-monster), and
[dominate person](ref/spell/dominate-person).

**Kill:** A kill spell kills or destroys an opponent outright, bypassing the target's depletable
statistics, typically with a Fortitude saving throw. Kill spells are better than incapacitate spells
because they don't wear off and there's no chance another enemy can easily reverse the spell (such
as with [dispel magic](ref/spell/dispel-magic)). The best of the kill spells still act as damage
spells if the target saves, so the caster is guaranteed some effect. Examples of kill spells are
[disintegrate](ref/spell/disintegrate), [finger of death](ref/spell/finger-of-death),
[phantasmal killer](ref/spell/phantasmal-killer), [power word kill](ref/spell/power-word-kill),
[slay living](ref/spell/slay-living), and [wail of the banshee](ref/spell/wail-of-the-banshee).

**Incapacitate:** An incapacitate spell makes the target unable to act against the caster,
effectively removing him from a battle for a period of time (possibly permanently) but at the risk
of other opponents reversing the incapacitated target's condition. Spells that cause an enemy to
flee count as incapacitate spells. Incapacitate spells are better than damage spells because they
allow the caster to bypass a target's depletable statistics, sometimes disabling an opponent with a
single spell. Examples of incapacitate spells are [fear](ref/spell/fear),
[flesh to stone](ref/spell/flesh-to-stone), [hold monster](ref/spell/hold-monster),
[hold person](ref/spell/hold-person), [power word stun](ref/spell/power-word-stun), and
[sleep](ref/spell/sleep).

**Damage:** A damage spell reduces the target's depletable statistics, bringing the target closer to
the point where that damage incapacitates it. Damage spells are reliable spells because all
creatures have depletable statistics of some sort and because most nonmagical attacks affect
depletable statistics (which means that the caster's fighter and rogue allies are helping overcome
the opponent). Damage spells are better than penalize spells because damage always stacks (penalties
do not) and if the caster and his allies deal enough damage, they'll eventually disable an opponent,
whereas it's possible to add penalties almost indefinitely and still have a somewhat viable
opponent. Examples of damage spells are [cone of cold](ref/spell/cone-of-cold),
[fireball](ref/spell/fireball), [lightning bolt](ref/spell/lightning-bolt),
[magic missile](ref/spell/magic-missile), [poison](ref/spell/poison), and
[sound burst](ref/spell/sound-burst).

**Penalize:** A penalize spell gives the target some penalty not related to its depletable
statistics, such as an attack penalty, an Armor Class penalty, restrictions on the kinds of actions
it can take, and so on. Penalize spells are the weakest sort of spells because in most cases the
caster can't kill an opponent with penalties and the penalties don't stack with themselves, so the
caster and his allies have to deal with the penalized opponent in some other way (typically through
damage spells and nonmagical attacks). Examples of penalize spells are [bane](ref/spell/bane),
[blindness/deafness](ref/spell/blindness-deafness),
[ray of enfeeblement](ref/spell/ray-of-enfeeblement), and [slow](ref/spell/slow).

There are exceptions to the above categories. For example, if dealing with a monster that has a lot
of hit points and deals substantial damage but only has a moderate chance of harming the caster's
allies, the caster may be better off trying to give the opponent an attack penalty (to decrease the
chance of the monster hitting) than trying to wear down its hit points (because during that time the
monster may be dealing a lot of damage to the caster's allies). In this case, a penalize spell that
reduces its attack bonus is better than a damage spell. As another example, the PCs may need to
question a defeated opponent, in which case an incapacitate spell is a better choice than a kill
spell (unless the PCs have some really good magic that lets them question the dead more effectively
than [speak with dead](ref/spell/speak-with-dead)).

Spells with variable effects may be more than one type of spell in the hierarchy depending on the
results - a [confusion](ref/spell/confusion) spell that causes a monster to babble incoherently is
an incapacitate spell, but if the spell causes it to attack one of its allies, it's a control spell.
Likewise, a [summon monster III](ref/spell/summon-monster-3) spell that summons a fiendish
constrictor snake is an incapacitate spell if the snake grapples an enemy, but it's just a damage
spell if it summons a fiendish boar, which only deals damage and has no special attacks. Balancing
these spells is tricky, as you have to consider their optimal usage.
