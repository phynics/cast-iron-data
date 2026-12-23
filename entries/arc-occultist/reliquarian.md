+++
id = "ref/arc-occultist/reliquarian"
kind = "archetype"
title = "Reliquarian"
aon = "ArchetypeDisplay.aspx?FixedName=Occultist%20Reliquarian"
source_ids = ["occult-origins"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "reliquarian", path = "json/archetypes_occultist.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/occultist" },
]
[[sources]]
publication = "occult-origins"
page = "14"

[fields]
kind = "archetype"
features = [
  { anchor = "faithful" },
  { anchor = "spells", level = 1 },
  { anchor = "domain" },
  { anchor = "diminished-focus-power", level = 1 },
  { anchor = "sacred-implements", level = 1 },
  { anchor = "orisons", level = 1 },
  { anchor = "divine-focus", level = 1 },
]
trades = [
  { alters = "Weapon and armor proficiencies", feature = "weapon-and-armor-proficiencies", by = ["faithful"] },
  { replaces = "Knacks", feature = "knacks", by = ["orisons"] },
  { alters = "Spells", feature = "spells", by = ["spells"] },
  { alters = "Focus powers", feature = "focus-powers", by = ["diminished-focus-power"] },
  { alters = "Implements", feature = "implements", by = ["sacred-implements"] },
  { alters = "Mental focus", feature = "mental-focus", by = ["divine-focus"] },
  { alters = "Alignment", feature = "alignment", by = ["faithful"] },
]
+++

Not all occultists derive their power from psychic impressions left on objects. Some find faith
first, and draw out the divine potential in religious relics. Many see these religious scholars as
eccentrics or heretics who pilfer holy magic with their bizarre rituals.

## Faithful {#faithful}

A reliquarian must worship a deity, and must be within one step of her deity's alignment, along
either the law/chaos axis or the good/evil axis. A reliquarian is proficient with her deity's
favored weapon in addition to her normal weapon and armor proficiencies.

## Spells {#spells}

A reliquarian's spells are considered divine spells, not psychic spells. The reliquarian's spells
use verbal components instead of thought components, and somatic components instead of emotional
components, and she uses a sacred implement (see below) as a divine focus.

This ability alters the occultist's spells.

## Domain {#domain}

A reliquarian gains access to one of her deity's [domains](ref/ability/domains). She treats her
occultist level as her cleric level for the purposes of access to domain powers and their strength.

Additionally, the reliquarian adds the domain's spells to her occultist spell list and her spells
known.

## Diminished Focus Power (Su) {#diminished-focus-power}

A reliquarian learns only the base focus power from one implement school at 1st level. She gains
additional focus powers as normal. This ability alters focus powers.

## Sacred Implements (Su) {#sacred-implements}

A reliquarian gains one implement school at 1st level. Additionally, the reliquarian gains a relic
of her god, typically a holy symbol of significant age, a fixture from a lost temple, or bone or
hair from a prominent historical figure of the religion. This grants the reliquarian access to one
of her deity's domains, as detailed above. Without this implement, the reliquarian cannot use her
domain powers and must succeed at a [Concentration](ref/rule/concentration) check to cast spells
from her domain. All of a reliquarian's future implements must be somehow representative of her
faith. This ability modifies implements.

## Orisons {#orisons}

A reliquarian gains one orison, or 0-level divine spell, each time she selects an implement school
(including when she again selects a school that she has already learned to use.) These orisons
otherwise behave as an occultist's knacks. This ability replaces knacks.

## Divine Focus (Su) {#divine-focus}

A reliquarian uses her Wisdom modifier, rather than her Intelligence modifier, to determine the
amount of mental focus available to her each day. This ability modifies mental focus.
