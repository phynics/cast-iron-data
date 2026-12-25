+++
id = "ref/racial-trait/half-elf/alternate-racial-traits/kindred-raised"
kind = "racial_trait"
title = "Kindred-Raised"
source_ids = ["inner-sea-races"]
section = ["Races", "Half-Elves", "Alternate Racial Traits"]
tags = ["alternate", "half elf"]
relations = [
  { kind = "part", target = "ref/race/half-elf", label = "alternate" },
]
[[sources]]
publication = "inner-sea-races"
page = "212"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/half-elf", replaces = ["ability-scores", "adaptability", "elven-immunities", "keen-senses", "multitalented"], gives = { ability_modifiers = { charisma = 2 }, ability_choice = 2, ability_choice_from = ["strength", "dexterity", "constitution", "intelligence", "wisdom"] } },
]
+++

While most think of people with one human and one elven parent when they think of half-elves, some
half-elves are raised by two half-elven parents. Such half-elves feel less like outsiders, making
them more confident, but less adaptable without the exposure to a human parent. They gain a +2 bonus
to Charisma and one other ability score of their choice. This racial trait replaces the half-elf's
usual racial ability score modifiers, as well as adaptability, elven immunities, keen senses, and
multitalented.
