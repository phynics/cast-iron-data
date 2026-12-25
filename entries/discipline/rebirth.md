+++
id = "ref/discipline/rebirth"
kind = "class_option"
title = "Rebirth"
source_ids = ["occult-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "rebirth", path = "json/class_ability_disciplines.json" },
]
access = [
  { who = "ref/race/samsaran", strength = "common" },
  { name = "Vudra", strength = "common" },
]
[[sources]]
publication = "occult-origins"
page = "17"

[fields]
kind = "class_option"
group = "psychic-discipline"
features = [
  { anchor = "past-life-memories" },
  { anchor = "mnemonic-esoterica" },
  { anchor = "resurgence", level = 5 },
  { anchor = "physical-regression", level = 13 },
]
+++

Your mind is forged from the most powerful memories of a multitude of lifetimes. You have
fragmentary knowledge of your prior lives and can leverage the experience gained during these
lifetimes into raw psychic power.

**Phrenic Pool Ability:** Charisma.

### Bonus Spells

_[Burst of insight](ref/spell/burst-of-insight)_ (1st), _[false life](ref/spell/false-life)_ (4th),
_[contact other plane](ref/spell/contact-other-plane)_ (6th),
_[ancestral memory](ref/spell/ancestral-memory)_ (8th), _[reincarnate](ref/spell/reincarnate)_
(10th), _[transformation](ref/spell/transformation)_ (12th),
_[ethereal jaunt](ref/spell/ethereal-jaunt)_ (14th), _[bilocation](ref/spell/bilocation)_ (16th),
_[akashic form](ref/spell/akashic-form)_ (18th).

**Discipline Powers:** Your myriad lives inspire diverse exceptional abilities.

## Past-Life Memories (Ex) {#past-life-memories}

You add a bonus equal to half your psychic level (minimum 1) to all
[Knowledge](ref/skill/knowledge-all) checks and can attempt all Knowledge skill checks untrained.

## Mnemonic Esoterica (Ex) {#mnemonic-esoterica}

By reaching into the recesses of your past lives, you gain knowledge beyond that of most psychics.
Select a single additional spellcasting class. Once per day when you prepare your spells, you can
add one spell from this class's spell list to your spells known and class spell list for 24 hours.
This spell must be 1 level lower than the highest-level spell you can cast, and you cast it as if it
were psychic magic (_Pathfinder RPG Occult Adventures_ 144). You can decide to change the
spellcasting class from which you draw this spell each time you gain a new level.

## Resurgence (Su) {#resurgence}

At 5th level when you would be reduced to 0 hit points or fewer by an attack, you can spend 2 points
from your phrenic pool as an immediate action to regain a number of hit points equal to 1d8 points
of damage + your psychic level. At 10th level, this ability's healing increases to 3d8 + your
psychic level. If this healing is insufficient to bring you above negative hit points, you are
automatically [stabilized](ref/misc/stable). If you would still be killed by the amount of damage
taken, you erupt with positive energy and heal all allies within 30-foot-radius
[burst](ref/misc/burst) for the amount you healed yourself.

## Physical Regression (Sp) {#physical-regression}

At 13th level, you can spend 2 points from your phrenic pool as a standard action once per day to
take on the form of one of your previous incarnations. This ability functions as the
_[polymorph](ref/spell/polymorph)_ spell, but its range is personal and its duration becomes 10
minutes per caster level.
