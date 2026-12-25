+++
id = "ref/spell/phantasmal-affliction"
kind = "spell"
title = "Phantasmal Affliction"
aon = "SpellDisplay.aspx?ItemName=Phantasmal%20Affliction"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "phantasmal_affliction", path = "json/spells7.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "221"

[fields]
kind = "spell"
school = "illusion"
subschools = ["phantasm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Witch", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, M (a drop of cod liver oil)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "living creature" },
]
duration = "see text"
saving_throw = "Will disbelief, then Fortitude or Will negates (see text)"
spell_resistance = "yes"
summary = { text = "Convince a target that it contracted an affliction.", publication = "ultimate-intrigue", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Mesmerist\
3: Arcanist, Psychic, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a drop of cod liver oil)
Range: close (25 ft. + 5 ft./2 levels)
Duration: see text
Saving throw: Will disbelief, then Fortitude or Will negates (see text)
Spell resistance: yes
Target: living creature
Subschool: phantasm
Descriptors: mind-affecting
:::

You cause the creature to believe she has a debilitating affliction. The target can attempt a Will
save to recognize the affliction as unreal. If that save fails, the creature suffers an imaginary
affliction of your choice.

_Curse:_ The target believes she has been cursed. She takes a permanent -4 penalty on attack rolls,
saves, ability checks, and skill checks for 1 hour per caster level. After her save to disbelieve,
the target attempts a second Will save to negate this effect.

_Poison:_ The target believes she has been poisoned. Choose a physical ability score. Each round for
6 rounds, plus 1 round per 5 caster levels, the target takes 1d3 points of damage to the chosen
ability score. Each turn, the creature can attempt a Fortitude save to negate the damage and end the
ongoing damage.

_Wasting:_ The target believes she has contracted a wasting disease. Each day, the creature takes
1d4 points of Constitution damage and becomes fatigued. A successful Fortitude save prevents this
damage. Two consecutive successful saves end the effect.

Since the affliction exists entirely in the creature's mind, phantasmal affliction is not affected
by normal cures like [neutralize poison](ref/spell/neutralize-poison) or
[remove disease](ref/spell/remove-disease), or other effects like
[delay poison](ref/spell/delay-poison) or the Heal skill. Ordinary immunities do not apply in this
case (though a creature immune to the affliction receives a +4 bonus on the Will save to disbelieve
the illusion). Constitution damage from the affliction can't kill the target. Instead, it causes the
target to fall unconscious like other forms of ability damage. Phantasmal affliction is a spell
effect and can be dispelled normally.

[Placebo effect](ref/spell/placebo-effect) counters and dispels phantasmal affliction.
