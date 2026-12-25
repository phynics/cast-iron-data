+++
id = "ref/arc-monk/underfoot-adept"
kind = "archetype"
title = "Underfoot Adept"
aon = "ArchetypeDisplay.aspx?FixedName=Monk%20Underfoot%20Adept"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "underfoot_adept", path = "json/archetypes_monk2.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/monk" },
]
access = [
  { who = "ref/race/halfling", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "65"

[fields]
kind = "archetype"
features = [
  { anchor = "underfoot-grace", level = 1 },
  { anchor = "underfoot-trip", level = 1 },
  { anchor = "improved-underfoot-grace", level = 5 },
]
trades = [
  { replaces = "Bonus feat gained at 1st level", feature = "bonus-feat", levels = [1], by = ["underfoot-grace"] },
  { replaces = "Stunning fist", feature = "stunning-fist", by = ["underfoot-trip"] },
  { replaces = "High jump", feature = "high-jump", by = ["improved-underfoot-grace"] },
]
+++

An underfoot adept turns his diminutive stature and unorthodox footwork into a powerful weapon.
Effortlessly moving across the battlefield, he ducks under the legs of larger creatures and then
topples them with surprising attacks. An underfoot adept has the following class features.

The following racial archetype is available to [halflings](ref/race/halfling).

## Underfoot Grace (Ex) {#underfoot-grace}

At 1st level, an underfoot adept uses his size and grace to avoid the attacks of those he passes.
When using the Acrobatics skill to avoid attacks of opportunity by moving through a threatened area
or an enemy's space, he only takes a -5 penalty when doing so at full speed, instead of the normal
-10 penalty. This ability replaces the bonus feat gained at 1st level.

## Underfoot Trip (Ex) {#underfoot-trip}

At 1st level, an underfoot adept learns a number of maneuvers and grabs that can cause even the
largest opponents to stumble and fall. He gains [Improved Trip](ref/feat/improved-trip) as a bonus
feat, even if he does not meet the requirements. At 4th level, and every four levels thereafter, he
acts as if he is one size larger for the purposes of determining the maximum size of creatures he
can [trip](ref/rule/trip) and when determining his CMB and CMD for purposes of a trip combat
maneuver. This ability replaces stunning fist.

## Improved Underfoot Grace (Ex) {#improved-underfoot-grace}

At 5th level, an underfoot adept's ability to avoid attacks of opportunity against those he passes
improves. When using the Acrobatics skill to avoid attacks of opportunity, while moving through a
threatened area or through an enemy's space, he takes no penalty when doing so at full speed. This
ability replaces high jump.
