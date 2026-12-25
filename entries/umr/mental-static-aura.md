+++
id = "ref/umr/mental-static-aura"
kind = "rule"
title = "Mental Static Aura"
source_ids = ["bestiary-5", "bestiary-6"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mental_static_aura", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "295"
[[sources]]
publication = "bestiary-6"
page = "295"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Within 30 ft., thought casting needs concentration. Also to keep concentrating, each turn.", written = true }
+++

## Mental Static Aura (Su)

A creature with this ability creates a field around itself that makes concentrating difficult for
those without this ability. Living creatures within 30 feet must succeed at a
[concentration](ref/rule/concentration) check (DC = 10 + 1/2 the HD of the creature with the mental
static aura + that creature's Charisma modifier) to cast a spell with a
[thought component](ref/rule/components-oa). Failing this check causes the spell to be lost with no
effect. In addition, all spellcasters must attempt this check at the start of their turns if they
are concentrating on an active spell or effect. Failing it means that they cease concentrating on
the spell or effect. Creatures with this ability are immune to its effects and can cast spells
normally.

**Format:** mental static (DC 18)

**Location:** Aura
