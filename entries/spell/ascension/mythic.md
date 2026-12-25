+++
id = "ref/spell/ascension/mythic"
kind = "rule"
title = "Ascension, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/ascension", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "113"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Lasts 1 day per level; you can be the focus. If so, your death drains the targets.", written = true }
+++

If you expend one use of mythic power when casting this spell, the duration increases to 1 day per
level, and you can use yourself as the focus for this spell instead of a lesser artifact. If you're
the focus, the targets retain their mythic tier only while they're within 100 feet of you, and if
you die, the spell immediately ends and all targets gain 1d4 permanent negative levels.
