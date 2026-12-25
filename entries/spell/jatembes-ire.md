+++
id = "ref/spell/jatembes-ire"
kind = "spell"
title = "Jatembe's Ire"
aon = "SpellDisplay.aspx?ItemName=Jatembe%27s%20Ire"
source_ids = ["arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "jatembes_ire", path = "json/spells6.json" },
]
access = [
  { who = "ref/rule/aff-i-school", strength = "common" },
]
[[sources]]
publication = "arcane-anthology"
page = "13"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["good"]
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Druid", level = 6 },
  { class = "Hunter", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 standard action"
components = "V, S, M (octopus or squid tentacle)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Area", value = "120-ft.-radius spread" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Vast vines grab evil creatures and wreck buildings. Tendrils deal 4d6+13 on a grapple.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 6: Arcanist, Druid, Hunter, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (octopus or squid tentacle)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Area: 120-ft.-radius spread
Descriptors: good
:::

The scholars of the [Magaambya](ref/rule/aff-i-school) claim that Old-Mage Jatembe developed this
spell to help eradicate the lost city of Ird, although such claims have never been confirmed. This
spell causes tall grass, weeds, and other plants to swell into Gargantuan vines and tendrils that
erupt from the ground, reaching for any structure or any creature of evil alignment, functioning
like black tentacles except as noted. When you are determining the tendrils' CMB, the tendrils use
your caster level as their base attack bonus and have a +13 bonus due to their Strength. Any tendril
that succeeds in grappling a foe deals 4d6+13 points of damage to the grappled creature.
Additionally, the tendrils created by this spell can detect evil auras, as if they had spent 3
rounds observing all creatures and objects within the spell's area using
[detect evil](ref/spell/detect-evil), and attack and impede the movement of only evil creatures,
though they also attack any structures in their area. Each structure suffers a single attack each
round; your caster level acts as the base attack bonus for these attacks, and the tendrils deal
4d6+13 points of damage on each successful attack. Creatures that lack evil auras are not attacked
or impeded by this spell.
