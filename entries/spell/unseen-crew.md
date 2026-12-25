+++
id = "ref/spell/unseen-crew"
kind = "spell"
title = "Unseen Crew"
aon = "SpellDisplay.aspx?ItemName=Unseen%20Crew"
source_ids = ["pirates-of-the-inner-sea"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "unseen_crew", path = "json/spells11.json" },
]
[[sources]]
publication = "pirates-of-the-inner-sea"
page = "29"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Summoner", level = 5 },
  { class = "Unchained Summoner", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, M"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Effect", value = "one invisible sailor per level" },
]
duration = "1 day/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Make one invisible sailor per level to crew a ship. They can't fight or speak.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Bard, Skald\
5: Arcanist, Sorcerer, Summoner, Unchained Summoner, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M
Range: long (400 ft. + 40 ft./level)
Duration: 1 day/level
Saving throw: none
Spell resistance: no
Effect: one invisible sailor per level
Subschool: creation
:::

An unseen crew member is an invisible, shapeless force that performs the duties of one crew member.
It can tie off ropes, hoist sails, swab decks, and other such duties. An unseen crew member
possesses no other skills. It cannot fight, speak, or even defend itself.

An unseen crew member has a Strength score of 10 and a Profession (sailor) score equal to half your
character level plus your Intelligence modifier (for witches and wizards) or your Charisma modifier
(for bards, sorcerers, and summoners). It cannot fly, but it can climb, swim, or walk with a base
speed of 20 feet.

An unseen crew member cannot be killed, but it dissipates if it takes more than 1 point of damage
per caster level you possess from area attacks (it gets no saves against attacks). If you attempt to
send an unseen crew member beyond the spell's range (measured from your current position), the crew
member ceases to exist.
