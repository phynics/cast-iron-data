+++
id = "ref/sorcbloodline/ghoul"
kind = "class_option"
title = "Ghoul"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ghoul", path = "json/class_ability_sorcerer_bloodlines.json" },
]
access = [
  { who = "ref/monster/ghoul", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "80"

[fields]
kind = "class_option"
group = "sorcerer-bloodline"
features = [
  { anchor = "bloodline-arcana" },
  { anchor = "ghoulish-claws", level = 1 },
  { anchor = "leathery-skin", level = 3 },
  { anchor = "ravenous-frenzy", level = 9 },
  { anchor = "earth-crawler", level = 15 },
  { anchor = "ghoulish-aspect", level = 20 },
]
+++

Your connection to the hungering undead shapes your magic.

**Class Skill:** [Stealth](ref/skill/stealth).

**Bonus Spells:** _ray of enfeeblement_ (3rd), _feast of ashes_ (5th), _vampiric touch_ (7th),
_fear_ (9th), _hungry earth_ (11th), _move earth_ (13th), _control undead_ (15th), _unholy aura_
(17th), _wail of the banshee_ (19th).

**Bonus Feats:** [Arcane Strike](ref/feat/arcane-strike), [Combat Casting](ref/feat/combat-casting),
[Power Attack](ref/feat/power-attack), [Skill Focus](ref/feat/skill-focus) (Knowledge \[religion\]),
[Spell Focus](ref/feat/spell-focus) (necromancy), [Toughness](ref/feat/toughness),
[Warren Digger](ref/feat/warren-digger), [Weapon Finesse](ref/feat/weapon-finesse).

## Bloodline Arcana {#bloodline-arcana}

Whenever you cast a spell of the necromancy school that deals hit point damage, you are healed of 1
hit point per spell level.

### Bloodline Powers

The dark energies that fuel your existence and undying hunger form the basis of your power.

## Ghoulish Claws (Su) {#ghoulish-claws}

Starting at 1st level, you can grow claws as a free action. These claws are treated as
[natural weapons](ref/umr/natural-attacks), allowing you to make two claw attacks as a full attack
using your full base attack bonus. Each of these attacks deals 1d4 points of damage + your Strength
modifier (1d3 if you are Small). At 5th level, creatures damaged with your claw attack are
[paralyzed](ref/rule/paralyzed) for 1 round, as the [ghoul](ref/monster/ghoul) ability (Fortitude
negates). At 7th level, the duration of the [paralysis](ref/umr/paralysis) increases to 1d4+1
rounds, and the claws are considered magic weapons for the purpose of overcoming DR. You can use
your claws for a number of rounds per day equal to 3 + your Charisma modifier. These rounds do not
need to be consecutive.

If you're a ghoul with this bloodline, instead of gaining this ability, your levels in sorcerer
stack with your racial Hit Dice when determining the DC of your [paralysis](ref/rule/paralysis) and
[disease](ref/carried/bestiary/rules/universal-monster-rules/disease) special abilities.

## Leathery Skin (Ex) {#leathery-skin}

At 3rd level, you gain cold [resistance](ref/umr/resistance) 5 and a +1 natural armor bonus to AC.
At 9th level, your cold resistance increases to 10 and natural armor bonus increases to +2. At 15th
level, your natural armor bonus increases to +4.

## Ravenous Frenzy (Ex) {#ravenous-frenzy}

At 9th level, you gain the benefits of _[haste](ref/spell/haste)_ for a number of rounds per day
equal to your sorcerer level. These rounds don't need to be consecutive. Each time you hit a
creature with two or more claw attacks during a full attack while affected by this ability, that
creature takes 1d4 points of [bleed](ref/rule/bleed) damage.

## Earth Crawler (Su) {#earth-crawler}

At 15th level, you gain a burrow speed of 30 feet. Additionally, as long as you are surrounded by at
least 5 feet of dirt or natural stone on all sides, you gain
[fast healing](ref/umr/fast-healing) 10. You can heal a number of hit points per day equal to 10 ×
your sorcerer level with this ability.

## Ghoulish Aspect (Su) {#ghoulish-aspect}

At 20th level, you take on aspects of the nature and appearance of ghouls. You no longer feel the
need to eat and are immune to hunger (though you are still able to consume flesh if you choose to).
You gain immunity to cold, nonlethal damage, paralysis, and sleep. You also gain DR 5/-.
Additionally, you gain the [stench](ref/umr/stench) ability with a radius of 10 feet. Creatures that
fail their Fortitude saving throws are [sickened](ref/misc/sickened) for 1d6+4 minutes. Use
[half](ref/misc/fractions-and-rounding) your sorcerer level instead of half your racial Hit Dice to
determine the saving throw DC.
