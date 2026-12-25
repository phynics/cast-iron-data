+++
id = "ref/racial-trait/goblin/alternate-racial-traits/junk-tinker"
kind = "racial_trait"
title = "Junk Tinker"
source_ids = ["inner-sea-races"]
section = ["Races", "Goblins", "Alternate Racial Traits"]
tags = ["alternate", "goblin"]
relations = [
  { kind = "part", target = "ref/race/goblin", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "215"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/goblin", changes = ["skilled"], note = "Replaces only the bonus on Stealth checks." },
]
+++

Goblins use ramshackle equipment and vehicles that seem like they should never function. Goblins
gain a +2 racial bonus on driving checks and on Craft checks to build or repair weapons or vehicles
without the proper tools. They can make the attempt with any material that can hold the right shape
for a few uses, but normally unfit materials produce items with the fragile quality. This racial
trait alters skilled, replacing the racial bonus on Stealth checks.
