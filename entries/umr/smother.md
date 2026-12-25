+++
id = "ref/umr/smother"
kind = "rule"
title = "Smother"
source_ids = ["mythic-adventures", "bestiary-4", "bestiary-5"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "smother", path = "json/umr.json" },
]
[[sources]]
publication = "mythic-adventures"
page = "228"
[[sources]]
publication = "bestiary-4"
page = "299"
[[sources]]
publication = "bestiary-5"
page = "299"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Grapple success cuts foe's held breath 1d6 rounds. At 0, suffocation DCs rise by 5.", written = true }
+++

## Smother (Ex)

If the creature's grappled opponent is holding its breath, the monster can force that opponent to
expel or consume some of its breath, or can otherwise reduce the time remaining until the target has
to attempt checks to avoid [suffocation](ref/rule/suffocation).

If the monster succeeds at a grapple check against the opponent, the remaining duration for which
the opponent can hold its breath decreases by 1d6 rounds. If this reduces the remaining time that
the creature can hold its breath to 0 rounds or fewer, the DCs of its suffocation checks increase
by 5. For example, if the monster is grappling a creature that has 10 rounds remaining before it has
to attempt suffocation checks, a successful grapple check reduces that duration by 1d6 rounds.

If the monster has another ability (such as [constrict](ref/umr/constrict)) that harms the opponent
when it succeeds at a grapple check, it can automatically use the smother ability when it succeeds
at the grapple check to use the other ability.

**Format:** smother

**Location:** Special Attacks
