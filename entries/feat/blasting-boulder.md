+++
id = "ref/feat/blasting-boulder"
kind = "feat"
title = "Blasting Boulder"
aon = "FeatDisplay.aspx?ItemName=Blasting%20Boulder"
source_ids = ["giants-revisited"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "blasting_boulder", path = "json/feat02.json" },
]
access = [
  { who = "ref/monster/giant-fire-fire-giant", strength = "common" },
]
[[sources]]
publication = "giants-revisited"
page = "19"

[fields]
kind = "feat"
prerequisites = "Smoking Boulder, base attack bonus +13, heated rock special attack."
prerequisite_feats = ["ref/feat/smoking-boulder"]
benefit = "You can infuse rocks thrown as part of an attack action with volatile fire energies, adding one of the following effects to a thrown rock affected by your Smoking Boulder feat."
+++

The boulders you hurl explode upon impact, laying waste to nearby creatures.\
**Prerequisites:** [Smoking Boulder](ref/feat/smoking-boulder), base attack bonus +13, heated rock
special attack.\
**Benefit:** You can infuse rocks thrown as part of an attack action with volatile fire energies,
adding one of the following effects to a thrown rock affected by your Smoking Boulder feat.

**Choking Smoke:** All creatures in the affected 10-foot-radius [spread](ref/misc/spread) are
[nauseated](ref/misc/nauseated) for 1 round.

**Concussive Blast:** Creatures in a 10-foot-radius [burst](ref/misc/burst) are
[deafened](ref/misc/deafened) and [staggered](ref/misc/staggered) for 1d4 rounds (Fortitude
negates).

**Incendiary Explosion:** The creature struck by this rock takes 4d6 points of fire damage, other
creatures within a 10-foot-radius burst take 2d6 points of damage, and all affected creatures catch
on fire. A successful Reflex save halves the fire damage taken and negates
[catching on fire](ref/rule/catching-on-fire).
