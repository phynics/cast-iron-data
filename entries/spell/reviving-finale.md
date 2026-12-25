+++
id = "ref/spell/reviving-finale"
kind = "spell"
title = "Reviving Finale"
aon = "SpellDisplay.aspx?ItemName=Reviving%20Finale"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "reviving_finale", path = "json/spells8.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "239"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Bard", level = 3 },
  { class = "Skald", level = 3 },
]
casting_time = "1 swift action"
components = "V, S"
range = "20 ft."
effects = [
  { label = "Area", value = "a 20-ft.-radius burst centered on you" },
]
duration = "instantaneous"
saving_throw = "Will half (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Allies cured 2d6 damage.", publication = "advanced-players-guide", page = "192" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Bard, Skald
Casting time: 1 swift action
Components: V, S
Range: 20 ft.
Duration: instantaneous
Saving throw: Will half (harmless)
Spell resistance: yes (harmless)
Area: a 20-ft.-radius burst centered on you
Subschool: healing
:::

You must have a bardic performance in effect to cast this spell. With a flourish, you immediately
end your bardic performance, and allies within the area of the spell regain 2d6 hit points. This
spell has no effect on undead creatures.
