from src.schemas import Relation
from src.extraction import validate_relations


DOCUMENTS = {
    "P1": {
        "abstract": (
            "Model predictive control improves "
            "constraint handling in autonomous systems."
        ),
        "url": "https://example.com/paper1"
    }
}


def test_valid_relation():

    relation = Relation(
        subject="Model predictive control",
        predicate="improves",
        object="constraint handling",
        source_id="P1",
        evidence=(
            "Model predictive control improves "
            "constraint handling"
        )
    )

    result = validate_relations([relation], DOCUMENTS)

    assert len(result) == 1
    assert result[0]["source_url"] == DOCUMENTS["P1"]["url"]


def test_unknown_source():

    relation = Relation(
        subject="MPC",
        predicate="improves",
        object="control",
        source_id="P99",
        evidence="Model predictive control"
    )

    result = validate_relations([relation], DOCUMENTS)

    assert result == []


def test_fabricated_evidence():

    relation = Relation(
        subject="MPC",
        predicate="guarantees",
        object="optimal performance",
        source_id="P1",
        evidence="MPC guarantees perfect performance."
    )

    result = validate_relations([relation], DOCUMENTS)

    assert result == []


def test_empty_evidence():

    relation = Relation(
        subject="MPC",
        predicate="improves",
        object="control",
        source_id="P1",
        evidence=""
    )

    result = validate_relations([relation], DOCUMENTS)

    assert result == []