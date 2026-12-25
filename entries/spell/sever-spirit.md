+++
id = "ref/spell/sever-spirit"
kind = "rule"
title = "Sever Spirit"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sever_spirit", path = "json/occult_rituals.json" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "239"

[fields]
kind = "list_row"
list = "ritual"
summary = { text = "Ritual severs a kami's ward or a companion bond. A failed ritual curses the caster.", written = true }
+++

**School** abjuration \[curse, evil\]; **Level** 6\
**Casting Time** 60 minutes\
**Components** V, S, M (salt mixed with the cremated remains of a family member or former friend), F
(a set of 43 holy symbols belonging to at least 10 different deities), SC (up to 8)\
**Skill Checks** Intimidate DC 34, 2 successes; Knowledge (local) DC 34, 3 successes; Sense Motive
DC 34, 1 success\
**Range** close (25 ft. + 5 ft./character level of the primary caster)\
**Target** one animal companion, eidolon, kami ward, or phantom (see text)\
**Duration** permanent\
**Saving Throw** Will negates, see text; **SR** no\
**Backlash** All casters take 3d6 points of damage and are sickened for 1 hour.\
**Failure** The primary caster requires twice as much food and water as a normal creature of its
species for 1 year (this is a curse effect, and it can be removed with
[remove curse](ref/spell/remove-curse) and similar effects).

### Effect

By reciting false litanies associated with the various deities represented among the holy symbol
foci, the primary caster shakes the unseen spiritual pillars of the mortal world. This ritual has no
visible effect to mortal eyes, but it creates a powerful rending cut in the world of spirits. By
successfully completing this ritual, the caster can achieve one of two goals: severing a kami from
its ward, or untethering a bound companion.

Sever Kami Ward: Successfully completing the ritual forces the ward's [kami](ref/family/kami) to
attempt a Will save (use the kami's Will save in the case of targeting its ward). On a failed save,
the kami loses its connection with its ward. This functions as if the kami's ward were destroyed:
the kami cannot merge with its ward, it loses its [fast healing](ref/umr/fast-healing), and it is
permanently sickened. Many kami suffering from this cruel fate transform into malicious oni.

Untether Companion: Successfully completing the ritual forces the creature whose animal or spiritual
companion, such as an eidolon or phantom, was targeted to attempt a Will save. Failing this save
causes the creature to lose its bond with the targeted animal companion or spirit. An animal
companion severed in this manner retains its abilities and statistics, but it gains an intense
loathing for its former master. In the case of eidolons or phantoms, the severed companion gains the
[unfettered eidolon](ref/monster/eidolon-unfettered) template or becomes an
[unfettered phantom](ref/monster/unfettered-phantom) with the appropriate Hit Dice. For creatures
with animal companions, this functions as if the creature's companion had been slain, allowing the
target to gain a new companion. For creatures with bonded spirits (such as
[spiritualists](ref/class/spiritualist)), the means of gaining a new companion are left to the GM's
discretion.
