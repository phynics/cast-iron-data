+++
id = "ref/spell/vengeful-stinger"
kind = "spell"
title = "Vengeful Stinger"
aon = "SpellDisplay.aspx?ItemName=Vengeful%20Stinger"
source_ids = ["inner-sea-gods"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vengeful_stinger", path = "json/spells11.json" },
]
access = [
  { who = "ref/faith/calistria", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "245"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
descriptors = ["poison"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 6 },
  { class = "Oracle", level = 6 },
  { class = "Shaman", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Summoner", level = 5 },
  { class = "Unchained Summoner", level = 5 },
  { class = "Warpriest", level = 6 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, DF, M (a living wasp)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level"
saving_throw = "Fortitude negates, see text"
spell_resistance = "no"
summary = { text = "Grow a tail that stings foes who hit you in melee. The sting can damage Dexterity.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Arcanist, Shaman, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard\
6: Cleric, Oracle, Warpriest
Casting time: 1 standard action
Components: V, S, DF, M (a living wasp)
Range: personal
Duration: 1 round/level
Saving throw: Fortitude negates, see text
Spell resistance: no
Target: you
Subschool: polymorph
Descriptors: poison
:::

You grow a long, wasp-like tail complete with stinger that can strike those who dare attack you.
While you are under the effects of this spell, when a creature adjacent to you hits you with a melee
attack, you can make an attack of opportunity with your stinging tail, even if your opponent's
attack would not otherwise provoke an attack of opportunity. You must otherwise be eligible to make
an attack of opportunity to use this ability. The attack is made with your full attack bonus, and
with a +2 sacred bonus on the attack roll. The stinging tail is considered a light weapon with a
critical range of 19-20/×2. On a successful hit, the target takes 1d8 points of damage plus an
amount of damage equal your Strength modifier and must succeed at a Fortitude save or it takes 1d4
points of Dexterity damage. This poison damage is also modified on a confirmed critical hit.

> _This spell is associated with [Calistria](ref/faith/calistria)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
