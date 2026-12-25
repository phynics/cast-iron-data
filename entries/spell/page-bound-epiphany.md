+++
id = "ref/spell/page-bound-epiphany"
kind = "spell"
title = "Page-Bound Epiphany"
aon = "SpellDisplay.aspx?ItemName=Page-Bound%20Epiphany"
source_ids = ["pathfinder-society-primer"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "page_bound_epiphany", path = "json/spells7.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-primer"
page = "10"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Magus", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Warpriest", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 round"
components = "V, S, F (a book with blank pages)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (see text)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Study a book for +1 per round on a Knowledge check. Bonus maxes out at +10.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 2: Arcanist, Bard, Cleric, Magus, Oracle, Skald, Sorcerer, Warpriest, Wizard
Casting time: 1 round
Components: V, S, F (a book with blank pages)
Range: personal
Duration: 1 round/level (see text)
Saving throw: none
Spell resistance: no
Target: you
:::

You magically scour the world's libraries for information that might refresh your memory about a
topic. Upon casting this spell, the focus book's pages fill with snippets and selections from
countless books. You can spend up to 1 round per caster level (maximum 10) reading these notes. You
may cease reading at any time, and when you do you can immediately attempt one Knowledge check with
a +1 circumstance bonus for each round you spent studying the book (maximum +10). The writing
disappears when the spell ends, and if you fail to succeed at a Knowledge check on the round you
stop reading the notes, you don't gain the benefits of this spell.
