+++
id = "ref/spell/song-of-the-kamis-gift"
kind = "rule"
title = "Song of the Kami's Gift"
source_ids = ["disciples-doctrine"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "song_of_the_kamis_gift", path = "json/occult_rituals.json" },
]
access = [
  { name = "Adherents of Sangpotshi", strength = "common" },
  { name = "Adherents of Tamashigo", strength = "common" },
]
[[sources]]
publication = "disciples-doctrine"
page = "32"

[fields]
kind = "list_row"
list = "ritual"
summary = { text = "Summon a kami to fight beside the casters for a day. It stays within 1 mile of its ward.", written = true }
+++

**School** conjuration (summoning); **Level** 5\
**Casting Time** 50 minutes\
**Components** V, S, M (an offering of food, artwork, or clothing valued at 100 gp), F (a
handcrafted shrine worth 500 gp), SC (up to 20)\
**Skill Checks** Knowledge (nature) DC 32, 3 successes; Knowledge (planes) DC 32, 2 successes\
**Range** 100 ft.\
**Effect** one summoned kami manifestation\
**Duration** 1 day (D)\
**Saving Throw** none; **SR** no\
**Backlash** The primary caster takes 2d6 points of damage and becomes exhausted. The secondary
casters become fatigued.\
**Failure** A [zuishin](ref/monster/kami-zuishin) appears and attacks all of the casters until the
zuishin or the casters are destroyed. Afterward, all kami completely ignore the casters for 1 year
and will not answer to any ritual in which any of those casters are involved.

### Effect

The primary caster appeals to a local kami to ask for assistance in battle. The casters must
assemble a shrine within 100 feet of the kami's ward. Once the ritual begins, the casters each utter
a unique prayer to the kami, complete with devotionals and explanations about why the kami's help is
needed. If the casting is successful, the kami manifests (as per
[summon monster V](ref/spell/summon-monster-5)) and fights alongside the casters. This kami uses the
statistics for a [kodama](ref/monster/kami-kodama) and refuses to move farther than 1 mile from its
ward.
