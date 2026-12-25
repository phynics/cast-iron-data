+++
id = "ref/spell/shadow-anchor/mythic"
kind = "rule"
title = "Shadow Anchor, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/shadow-anchor", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "107"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Adds tier to tether CMD; escapes can go astray. Failed save: lands on Shadow Plane.", written = true }
+++

Add your tier to the CMD of the shadow tether. A creature attempting to escape the shadow tether
using planar travel or teleportation must succeed at a Will saving throw or be shunted to the Plane
of Shadow instead of its intended destination, as if it had cast shadow walk (if the target could
not reach the Shadow Plane from its current location using shadow walk, this aspect of the spell has
no effect).
