from src.risk import allow_new_position


def test_allows_position_below_limit() -> None:
    assert allow_new_position(open_positions=0, max_open_positions=1).approved


def test_blocks_position_at_limit() -> None:
    assert not allow_new_position(open_positions=1, max_open_positions=1).approved
