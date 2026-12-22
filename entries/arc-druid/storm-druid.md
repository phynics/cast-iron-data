+++
id = "ref/arc-druid/storm-druid"
kind = "archetype"
title = "Storm Druid"
aon = "ArchetypeDisplay.aspx?FixedName=Druid%20Storm%20Druid"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "storm_druid", path = "json/archetypes_druid2.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/druid" },
]
[[sources]]
publication = "ultimate-magic"
page = "40"

[fields]
kind = "archetype"
features = [
  { anchor = "spontaneous-domain-casting", level = 1 },
  { anchor = "nature-bond" },
  { anchor = "windwalker", level = 2 },
  { anchor = "stormvoice", level = 3 },
  { anchor = "eyes-of-the-storm", level = 4 },
  { anchor = "windlord", level = 9 },
  { anchor = "storm-lord", level = 13 },
]
trades = [
  { replaces = "Spontaneous casting", feature = "spontaneous-casting", by = ["spontaneous-domain-casting"] },
  { replaces = "Woodland stride", feature = "woodland-stride", by = ["windwalker"] },
  { replaces = "Trackless step", feature = "trackless-step", by = ["stormvoice"] },
  { replaces = "Resist nature's lure", feature = "resist-nature-s-lure", by = ["eyes-of-the-storm"] },
  { replaces = "Venom immunity", feature = "venom-immunity", by = ["windlord"] },
  { replaces = "A thousand faces", feature = "a-thousand-faces", by = ["storm-lord"] },
  { alters = "Nature bond", feature = "nature-bond", by = ["nature-bond"] },
]
+++

While most druids focus their attention upon the rich earth and the bounty of nature that springs
forth from it, the storm druid's eyes have ever been cast to the skies and the endless expanse of
blue, channeling the most raw and untamed aspects of nature.

## Spontaneous Domain Casting {#spontaneous-domain-casting}

A storm druid can channel stored spell energy into domain spells that she has not prepared ahead of
time. She can "lose" a prepared spell in order to cast any domain spell of the same level or lower.
This replaces spontaneous casting.

## Nature Bond (Ex) {#nature-bond}

A storm druid may not choose an animal companion. A storm druid must choose the
[Air](ref/domain/air) or [Weather](ref/domain/weather) domain, or the Cloud, Storm, or Wind
subdomain (see page 86 of the _Advanced Player's Guide_ for subdomains).

## Windwalker (Ex) {#windwalker}

At 2nd level, the penalties from natural or magical wind effects (see page 439 of the _Core
Rulebook_) are treated as one step less severe for a storm druid. This ability replaces woodland
stride.

## Stormvoice (Ex) {#stormvoice}

At 3rd level, a storm druid's voice can magically carry over howling winds and peals of thunder.
Whenever a Perception check is needed to hear the druid's voice, the DC is reduced by an amount
equal to the druid's level. This ability replaces trackless step.

## Eyes of the Storm (Ex) {#eyes-of-the-storm}

At 4th level, a storm druid can see through 10 feet of magical fog, mist, gas, wind, rain, or
similar inclement weather conditions, ignoring any concealment it might grant. This distance
increases by 5 feet for every 4 levels beyond 4th. This ability replaces resist nature's lure.

## Windlord {#windlord}

At 9th level, a storm druid can select another domain or subdomain from those available to her
through her nature bond. This ability replaces venom immunity.

## Storm Lord (Ex) {#storm-lord}

At 13th level, a storm druid is unaffected by natural and magical wind effects. She also becomes
immune to deafness and gains +2 bonus on saving throws against sonic effects. This ability replaces
a thousand faces.
