+++
id = "ref/spell/healing-token"
kind = "spell"
title = "Healing Token"
aon = "SpellDisplay.aspx?ItemName=Healing%20Token"
source_ids = ["healers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "healing_token", path = "json/spells5.json" },
]
access = [
  { name = "Priests of healing deities", strength = "common" },
]
[[sources]]
publication = "healers-handbook"
page = "9"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, DF"
range = "touch"
effects = [
  { label = "Target", value = "one touched holy symbol per 3 caster levels" },
]
duration = "10 minutes/level"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Holy symbols let their bearers ask you for healing. You can answer as an immediate action.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Cleric, Druid, Hunter, Inquisitor, Oracle, Paladin, Ranger, Shaman, Warpriest
Casting time: 1 standard action
Components: V, S, DF
Range: touch
Duration: 10 minutes/level
Saving throw: Will negates (object)
Spell resistance: yes (object)
Target: one touched holy symbol per 3 caster levels
Subschool: healing
:::

You imbue one touched holy symbol per 3 caster levels with a connection to your own divine power,
turning the touched holy symbols into tokens of healing. Each of the targeted holy symbols can
represent any deity regardless of the deity's actual alignment.

As long as you wear or carry your divine focus, any creature carrying a token of healing can make a
plea for healing in a language you understand as a standard action. When they do this, you are
silently alerted to the plea for healing and can magically heal the target as an immediate action
anytime before the end of your next turn.

The magical healing you use to do this can be either a supernatural ability that heals damage (if
you have uses available) or a spell or [spell-like ability](ref/umr/spell-like-abilities) that
belongs to the healing subschool (if you can cast any). In either case, to use the ability or cast
the spell through this spell, you must be able to include or target that creature, and the ability's
activation time or spell's casting time must be no longer than one standard action.

If the ability or healing spell you use through a token would affect multiple creatures, such as
mass cure light wounds, the ability or spell affects the creature that pleaded for healing as well
as any other creatures within the healing spell's normal range that are also holding a holy symbol
imbued with this spell.

So, for example, when you use mass cure light wounds through a holy symbol that has been turned into
a token of healing, that spell would heal the creature holding the token that pleaded for healing as
well as one creature per level that is also holding a token (no two of which can be more than 30
feet apart). However, the mass cure light wounds spell would heal only creatures within range that
are holding tokens.
