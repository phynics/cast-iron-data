+++
id = "ref/feat/seeker-of-the-eternal-emperor"
kind = "feat"
title = "Seeker of the Eternal Emperor"
aon = "FeatDisplay.aspx?ItemName=Seeker%20of%20the%20Eternal%20Emperor"
source_ids = ["heroes-of-the-high-court"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "seeker_of_the_eternal_emperor", path = "json/feat13.json" },
]
relations = [
  { kind = "prerequisite", target = "ref/feat/enlarge-spell", label = "or" },
  { kind = "prerequisite", target = "ref/feat/extend-spell", label = "or" },
]
access = [
  { name = "Oracular Council of Po Li", strength = "common" },
]
[[sources]]
publication = "heroes-of-the-high-court"
page = "18"

[fields]
kind = "feat"
prerequisites = "Enlarge Spell or Extend Spell, oracle's curse class feature."
prerequisite_feats = ["ref/feat/enlarge-spell", "ref/feat/extend-spell"]
benefit = "Treat your oracle level as 1 lower (minimum 1st level) when determining the effects of your oracle's curse. You don't require additional time to spontaneously cast divination spells modified by the Enlarge Spell or Extend Spell metamagic feats."
normal = "Applying a metamagic feat to a spontaneously cast spell increases the casting time of the spell."
+++

You lend some of your oracular powers to the leaders of Po Li in their search for the reborn Eternal
Emperor, learning useful techniques to extend your divinations.\
**Prerequisites:** [Enlarge Spell](ref/feat/enlarge-spell) or [Extend Spell](ref/feat/extend-spell),
oracle's curse class feature.\
**Benefit:** Treat your oracle level as 1 lower (minimum 1st level) when determining the effects of
your oracle's curse. You don't require additional time to spontaneously cast divination spells
modified by the Enlarge Spell or Extend Spell metamagic feats.\
**Normal:** Applying a metamagic feat to a spontaneously cast spell increases the casting time of
the spell.
