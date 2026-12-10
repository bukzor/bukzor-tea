from recertify.ledger import Claims, claim_of, claims, verdicts

LEDGER = """\
# A ledger

* PIPELINE+: the score -- ontology: partition
  * REGROUP <- PATH_RULES+: a sequence regroups
  * ~~OLD~~: withdrawn
  * PLAN! (todo) <- PIPELINE+: to do
  * DATED! (2026-12-09): "the owner's words"
  * MENTIONED (direct or transitive), a bullet opening with a label
  * MENTIONED's join, likewise
prose naming NOT_A_CLAIM
"""


def test_the_claims_are_the_labelled_bullets_and_retraction_is_kept_apart():
    assert claims(LEDGER) == Claims(
        live=frozenset({"PIPELINE", "REGROUP", "PLAN", "DATED"}),
        retracted=frozenset({"OLD"}),
    )


def test_a_test_certifies_the_claim_its_name_spells():
    assert claim_of("test_regroup") == "REGROUP"
    assert claim_of("test_move_keeps__into_a_namer") == "MOVE_KEEPS"
    assert claim_of("test_regroup[2-3]") == "REGROUP"


def test_each_test_is_judged_against_the_claim_it_names():
    found = claims(LEDGER)
    outcomes = {
        "test_regroup": True,
        "test_pipeline__x": False,
        "test_old": True,
        "test_gone": True,
    }
    assert verdicts(found, outcomes) == [
        ("FAIL", "PIPELINE", "test_pipeline__x"),
        ("PASS", "REGROUP", "test_regroup"),
        ("RETRACTED", "OLD", "test_old"),
        ("NO CLAIM", "GONE", "test_gone"),
    ]
