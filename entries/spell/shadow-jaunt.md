+++
id = "ref/spell/shadow-jaunt"
kind = "spell"
title = "Shadow Jaunt"
aon = "SpellDisplay.aspx?ItemName=Shadow%20Jaunt"
source_ids = ["villain-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shadow_jaunt", path = "json/spells15.json" },
]
[[sources]]
publication = "villain-codex"
page = "81"

[fields]
kind = "spell"
school = "illusion"
subschools = ["shadow"]
descriptors = ["shadow"]
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Summoner", level = 4 },
  { class = "Unchained Summoner", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous and 1 round; see text"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Teleport between shadows, leaving a decoy image. Concealment for 1 round after.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 3: Antipaladin\
4: Arcanist, Bard, Skald, Sorcerer, Spiritualist, Summoner, Unchained Summoner, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous and 1 round; see text
Saving throw: none
Spell resistance: no
Target: you
Subschool: shadow
Descriptors: shadow
:::

You instantly travel between shadows to a point within range, though line of sight is not necessary.
You leave a shadowy image of yourself in your former location and are wrapped in shadow at your
destination; you can attempt a Stealth check as a free action to hide in your new location.
Creatures that fail opposed Perception checks typically aren't aware that you are no longer at your
former location unless they are familiar with this spell and identify the effects. Any attack on
your former location causes the shadows to disperse, allowing any creature that can see your former
location to immediately notice your disappearance. In addition, for 1 round, the envelope of shadow
around you grants you concealment (20% miss chance). This spell doesn't function if there are no
shadows within 5 feet of your starting location, and you can't travel through your own shadow. If
you choose a destination that has no shadows, you appear from the shadow closest to your destination
that's within the spell's range (this could be your starting location if there are no other shadows
within the spell's range).
