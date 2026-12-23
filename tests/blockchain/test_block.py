from time import time

import pytest

from crypto_lab.blockchain.block import Block


@pytest.fixture
def block() -> Block:

    index = 7
    data = "89"
    previous_hash = "63a482b50e456478d254f471c78d0e1747801405bdfedb31c15c677ff591eace"

    block = Block(index, data, previous_hash)

    return block


def test_block_creation(block: Block) -> None:

    index = 7
    data = "89"
    previous_hash = "63a482b50e456478d254f471c78d0e1747801405bdfedb31c15c677ff591eace"
    nonce = 0

    assert block.index == index
    assert block.data == data
    assert block.previous_hash == previous_hash
    assert block.nonce == nonce


def test_block_hash_format(block: Block) -> None:

    assert isinstance(block, Block)
    assert isinstance(block.hash, str)
    assert len(block.hash) == 64


def test_block_hash_consistency(block: Block) -> None:

    hash_calc = block.calculate_hash()

    assert block.hash == hash_calc


def test_block_hash_determinism(block: Block) -> None:

    hash_calc_1 = block.calculate_hash()
    hash_calc_2 = block.calculate_hash()

    assert hash_calc_1 == hash_calc_2


@pytest.mark.parametrize(
    "attribute, new_value",
    [
        ("index", 8),
        ("timestamp", 1700000000.0),
        ("data", "99"),
        ("previous_hash", "0" * 64),
        ("nonce", 7),
    ],
)
def test_block_hash_changes_when_attribute_changes(
    block: Block,
    attribute: str,
    new_value: str | int | float,
) -> None:
    hash_first = block.hash
    setattr(block, attribute, new_value)
    hash_second = block.calculate_hash()
    assert hash_first != hash_second


def test_calculate_hash_does_not_modify_stored_hash(block: Block) -> None:
    original_hash = block.hash

    block.data = "99"

    new_hash = block.calculate_hash()

    assert new_hash != block.hash
    assert block.hash == original_hash


def test_block_hash_serialization_unambiguity() -> None:

    index_1 = 1
    index_2 = 12
    data_1 = "23"
    data_2 = "3"
    previous_hash = "0" * 64

    block_1 = Block(index_1, data_1, previous_hash)
    block_2 = Block(index_2, data_2, previous_hash)

    block_2.timestamp = block_1.timestamp

    assert block_1.calculate_hash() != block_2.calculate_hash()


def test_block_timestamp_defaults_to_current_time() -> None:

    before = time()

    block = Block(3, "333", "0" * 64)

    after = time()

    assert before <= block.timestamp <= after


@pytest.mark.parametrize(
    "timestamp",
    [1700000000.0, 0.0],
)
def test_block_uses_provided_timestamp(timestamp: float) -> None:

    block = Block(3, "333", "0" * 64, timestamp)

    assert block.timestamp == timestamp


def test_block_uses_provided_nonce() -> None:
    index = 7
    data = "89"
    previous_hash = "63a482b50e456478d254f471c78d0e1747801405bdfedb31c15c677ff591eace"
    nonce = 3

    block = Block(index, data, previous_hash, nonce=nonce)

    assert block.nonce == nonce


@pytest.mark.parametrize("difficulty", [-1, 5])
def test_mine_rejects_out_of_range_difficulty(block: Block, difficulty: int) -> None:
    with pytest.raises(ValueError, match="Difficulty must be between 0 and 4."):
        block.mine(difficulty)


@pytest.mark.parametrize("difficulty", ["2", 2.0, True, False, None])
def test_mine_rejects_invalid_difficulty_type(block: Block, difficulty: object) -> None:
    with pytest.raises(TypeError, match="Difficulty must be an integer."):
        block.mine(difficulty)


@pytest.mark.parametrize("difficulty", [1, 2, 3])
def test_mine_produces_valid_hash(block: Block, difficulty: int) -> None:
    block.mine(difficulty)

    assert block.hash.startswith("0" * difficulty)
    assert block.hash == block.calculate_hash()


def test_mine_with_zero_difficulty_preserves_nonce(block: Block) -> None:
    block.nonce = 7
    block.mine(0)
    assert block.nonce == 7
    assert block.hash == block.calculate_hash()


def test_mine_preserves_block_attributes(block: Block) -> None:
    index = block.index
    data = block.data
    previous_hash = block.previous_hash
    timestamp = block.timestamp

    block.mine(2)

    assert block.index == index
    assert block.data == data
    assert block.previous_hash == previous_hash
    assert block.timestamp == timestamp


def test_mine_finds_expected_nonce() -> None:
    block = Block(
        index=7,
        data="89",
        previous_hash="0" * 64,
        timestamp=1700000000.0,
        nonce=7,
    )
    block.mine(2)

    assert block.nonce == 500
    assert block.hash == block.calculate_hash()


@pytest.mark.parametrize("difficulty", [0, 1, 2, 3])
def test_has_valid_pow_accepts_mined_block(block: Block, difficulty: int) -> None:
    block.mine(difficulty)
    assert block.has_valid_pow(difficulty) is True


def test_has_valid_pow_rejects_forged_hash(block: Block) -> None:
    block.mine(2)
    last_symbol = "0" if block.hash[-1] == "1" else "1"
    block.hash = block.hash[0:-1] + last_symbol
    assert block.has_valid_pow(2) is False


def test_has_valid_pow_rejects_insufficient_work() -> None:
    block = Block(
        index=7,
        data="89",
        previous_hash="0" * 64,
        timestamp=1700000000.0,
        nonce=7,
    )

    assert block.hash == block.calculate_hash()
    assert block.has_valid_pow(2) is False


@pytest.mark.parametrize(
    "difficulty, expected_exception",
    [
        (-1, ValueError),
        (5, ValueError),
        ("2", TypeError),
        (2.0, TypeError),
        (True, TypeError),
        (False, TypeError),
        (None, TypeError),
    ],
)
def test_has_valid_pow_rejects_invalid_difficulty(
    block: Block, difficulty: object, expected_exception: type[Exception]
) -> None:
    with pytest.raises(expected_exception):
        block.has_valid_pow(difficulty)


@pytest.mark.parametrize("tampered", [True, False])
def test_has_valid_pow_does_not_modify_block(block: Block, tampered: bool) -> None:
    block.mine(2)

    if tampered:
        block.hash = "f" * 64

    old_index = block.index
    old_data = block.data
    old_previous_hash = block.previous_hash
    old_timestamp = block.timestamp
    old_nonce = block.nonce
    old_hash = block.hash

    assert block.has_valid_pow(2) is not tampered

    assert block.index == old_index
    assert block.data == old_data
    assert block.previous_hash == old_previous_hash
    assert block.timestamp == old_timestamp
    assert block.nonce == old_nonce
    assert block.hash == old_hash
