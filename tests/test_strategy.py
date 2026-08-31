from src.strategy import decide


def test_default_decision_fails_closed() -> None:
    assert decide().action == "NO_TRADE"
