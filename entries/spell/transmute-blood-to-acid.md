+++
id = "ref/spell/transmute-blood-to-acid"
kind = "spell"
title = "Transmute Blood To Acid"
aon = "SpellDisplay.aspx?ItemName=Transmute%20Blood%20To%20Acid"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "transmute_blood_to_acid", path = "json/spells10.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "244"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["acid", "pain"]
levels = [
  { class = "Arcanist", level = 9 },
  { class = "Psychic", level = 9 },
  { class = "Sorcerer", level = 9 },
  { class = "Wizard", level = 9 },
]
casting_time = "1 standard action"
components = "V, S, M (a wax doll and a vial of acid worth 10 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "concentration (maximum 1 round/5 levels)"
saving_throw = "Fortitude half"
spell_resistance = "yes"
summary = { text = "Target takes acid damage each round, and its attackers take acid damage.", publication = "ultimate-magic", page = "203" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 9: Arcanist, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a wax doll and a vial of acid worth 10 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: concentration (maximum 1 round/5 levels)
Saving throw: Fortitude half
Spell resistance: yes
Target: one living creature
Descriptors: acid, pain
:::

You transmute blood in the target's body to acid, dealing 1d6 points of acid damage/2 levels
(maximum 12d6) each round. The creature is staggered and sickened by the debilitating pain. A
successful Fortitude save each round halves the damage and negates the staggered condition for 1
round. If this damage reduces the creature to 0 or fewer hit points, it dissolves, leaving only the
barest trace of remains. A dissolved creature's equipment is unaffected.

Anyone who strikes the target with a non-reach melee weapon, natural weapon, or unarmed attack takes
3d6 points of acid damage as the acidic blood sprays on the attacker. If the attack is from a
piercing or slashing manufactured weapon, the weapon also takes this damage.

This spell has no effect on creatures immune to critical hits or bleed effects.
