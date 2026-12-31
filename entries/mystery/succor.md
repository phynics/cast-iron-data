+++
id = "ref/mystery/succor"
kind = "class_option"
title = "Succor"
source_ids = ["healers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "succor", path = "json/class_ability_mysteries.json" },
]
[[sources]]
publication = "healers-handbook"
page = "20"

[fields]
kind = "class_option"
group = "oracle-mystery"
features = [
  { anchor = "combat-healer" },
  { anchor = "curse-of-dampening" },
  { anchor = "enhanced-cures" },
  { anchor = "enhanced-inflictions" },
  { anchor = "perfect-aid" },
  { anchor = "pitiful-foe" },
  { anchor = "shell-of-succor" },
  { anchor = "soul-siphon" },
  { anchor = "spirit-boost" },
  { anchor = "teamwork-mastery" },
  { anchor = "sec-final-revelation", level = 20 },
]
+++

Deities: [Milani](ref/faith/milani), [Pharasma](ref/faith/pharasma), [Qi Zhong](ref/faith/qi-zhong),
[Sarenrae](ref/faith/sarenrae).

**Class Skills:** An oracle with the succor mystery adds [Handle Animal](ref/skill/handle-animal),
[Knowledge (nature)](ref/skill/knowledge-nature), and [Survival](ref/skill/survival) to her list of
class skills.

**Bonus Spells:** _Ray of enfeeblement_ (2nd), _shield of fortification_ (4th), _coordinated effort_
(6th), _greater shield of fortification_ (8th), _stoneskin_ (10th), _greater heroism_ (12th),
_expend_ (14th), _greater spellcrash_ (16th), _wall of suppression_ (18th).

### Revelations

An oracle with the succor mystery can choose from any of the following revelations.

## Combat Healer (Su) {#combat-healer}

As per the [battle](ref/mystery/battle) mystery revelation of the same name (_Pathfinder RPG
Advanced Player's Guide_ 45).

## Curse of Dampening (Su) {#curse-of-dampening}

You diminish one target within 30 feet as a standard action, making its attacks weaker. Whenever the
target would roll to deal damage with an attack or spell, it deals the minimum amount of damage.
This curse lasts for 1 round per 2 oracle levels you have (minimum 1). A successful Will saving
throw negates this effect. This is a mind-affecting curse effect. You can use this revelation once
per day, plus one additional time at 11th level and 15th level. You must be at least 7th level
before selecting this revelation.

## Enhanced Cures (Su) {#enhanced-cures}

As per the [life](ref/mystery/life) oracle mystery revelation of the same name (_Advanced Player's
Guide_ 49).

## Enhanced Inflictions (Su) {#enhanced-inflictions}

You recognize that harming your enemies is sometimes the only way to help your allies, and so your
wrath is particularly fierce. Whenever you cast an inflict spell (a spell with the word "inflict" in
the name), the maximum amount of damage dealt by the spell is based on your oracle level, not the
limit based on the spell. For example, an 11th-level oracle of succor with this revelation can cast
_[inflict light wounds](ref/spell/inflict-light-wounds)_ to deal 1d8+11 points of damage instead of
the normal 1d8+5 maximum.

## Perfect Aid (Ex) {#perfect-aid}

You can effortlessly give aid to your allies, whether that means providing them with help attacking
or defending them in the heat of combat. You gain [Bodyguard](ref/feat/bodyguard) as a bonus feat,
and whenever you use the [aid another](ref/rule/aid-another-2) action to provide a bonus on attack
rolls or to AC to one of your allies, the bonus you provide increases by 1. This bonus increases by
1 at 4th level and every 5 oracle levels thereafter (to a maximum of +5 at 19th level). It doesn't
stack with other feats or class features that improve the bonus you provide when using the aid
another action. This revelation also counts as the [Combat Expertise](ref/feat/combat-expertise)
feat, but only for the purpose of meeting the prerequisites of the [Swift Aid](ref/feat/swift-aid)
feat and any feat that lists Swift Aid as a prerequisite.

## Pitiful Foe (Su) {#pitiful-foe}

You can temporarily curse one target within 30 feet as a standard action, making it pitiful and
ineffective in battle. While this ability is in effect, the target is never considered to be
threatening you or your allies, even if it is armed and you or your allies are standing in a square
into which it can make a melee attack. If the target rolls a natural 20 on an attack roll or saving
throw, the attack or saving throw is not an automatic success (as would be normal) and whether it is
successful is instead determined normally. Additionally, the target automatically fails all rolls to
confirm critical hits. This curse lasts for 1 round per 2 oracle levels you have (minimum 1). A
successful Will saving throw negates this effect. This is a mind-affecting curse effect. You can use
this revelation once per day, plus one additional time at 7th and 15th levels.

## Shell of Succor (Su) {#shell-of-succor}

You can surround an ally with bolstering energies that supplement its health and grant it extra
vigor. With a touch from you (a standard action), one creature gains a ward of restorative energy,
granting it a number of [temporary hit points](ref/rule/temporary-hit-points) equal to your Charisma
bonus + 1d6 per 2 oracle levels you have (maximum 10d6). These temporary hit points last 1 minute
per oracle level you have.

The target always loses these temporary hit points first, even before other temporary hit points
(including those from, for example, the _[purify body](ref/spell/purify-body)_ spell on page 9 or a
kineticist's [force ward](ref/kinetic/force-ward) defense wild talent). If an attack deals fewer
points of damage than the target has as temporary hit points from shell of succor, it still reduces
those temporary hit points but otherwise counts as a miss for the purpose of abilities that trigger
on a hit or a miss.

You can use this revelation once per day, plus one additional time at 11th and 19th levels. You must
be at least 3rd level before selecting this revelation.

## Soul Siphon (Su) {#soul-siphon}

As per the [bones](ref/mystery/bones) oracle mystery revelation of the same name (_Advanced Player's
Guide_ 46).

## Spirit Boost (Su) {#spirit-boost}

As per the [life](ref/mystery/life) oracle mystery revelation of the same name (_Advanced Player's
Guide_ 49).

## Teamwork Mastery (Ex, Sp) {#teamwork-mastery}

You are an immaculate team player and can distribute your team-based insights to your allies with a
touch. This revelation grants you a bonus teamwork feat. You must meet the teamwork feat's
prerequisites, if any.

Additionally, you can touch an ally as a standard action to confer upon it the benefits of any one
teamwork feat that you have. This effect persists for a number of rounds equal to
[1/2](ref/misc/fractions-and-rounding) your oracle level (minimum 1). You can confer the benefits of
a teamwork feat you have a number of times per day equal to 3 + your Charisma modifier.

## Final Revelation {#sec-final-revelation}

You become a beacon of aid and assistance to your allies and those you deem worthy of receiving your
succoring magical benefits. You can apply any one of the following metamagic feats to any spell you
cast that targets one or more of your allies without increasing the level or casting time:
[Enlarge Spell](ref/feat/enlarge-spell), [Extend Spell](ref/feat/extend-spell),
[Silent Spell](ref/feat/silent-spell), or [Still Spell](ref/feat/still-spell). You do not need to
have these feats to use this ability, and you can use this ability any number of times per day on
any spell that can be affected by the listed metamagic feats.
